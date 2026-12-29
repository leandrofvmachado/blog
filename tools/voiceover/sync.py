"""Find when each step of the deck is spoken in the voiceover.

    .venv/bin/python sync.py <audio> <cues.json> <timeline.json> [--model small]

Transcribes the audio with faster-whisper (word timestamps, cached next to the timeline),
then aligns the step texts to the words in order. A step whose text is not found (or that
has no text, like a photo swap) is placed by interpolation between its neighbours.
timeline.json is meant to be edited by hand: change any "t" and render again.
"""
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

LEAD = 0.15      # the step appears slightly before the word is said
MIN_GAP = 0.35   # two step changes never closer than this
THRESHOLD = 0.5  # share of a cue's words that must be heard for it to count as found


def norm(text):
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", text)


def transcribe(audio, cache, model_name):
    if cache.exists():
        return json.loads(cache.read_text())
    from faster_whisper import WhisperModel
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(str(audio), language="pt", word_timestamps=True, vad_filter=True)
    words = []
    for seg in segments:
        for w in seg.words:
            words.append({"w": w.word.strip(), "start": round(w.start, 2)})
        print(f"\r  transcribed {seg.end:.0f}s", end="", flush=True)
    print()
    cache.write_text(json.dumps(words, ensure_ascii=False))
    return words


def similar(a, b):
    return a == b or (len(a) > 3 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.8)


def score(cue, heard, j):
    """Share of the cue's words heard in the window starting at word j (which must be one of its first two)."""
    window = heard[j:j + len(cue) + 3]
    if not window or not any(similar(window[0], c) for c in cue[:2]):
        return 0.0
    return sum(any(similar(c, h) for h in window) for c in cue) / len(cue)


def align(cues, heard):
    """Monotonic DP: pick a start word for as many cues as possible, in order, maximising score."""
    n = len(heard)
    best = [0.0] * (n + 1)          # best[j]: best total with the last match starting before j
    choice = []                      # per cue: {j: (score, prev_best_index)}
    for cue in cues:
        toks = norm(cue["text"])
        new = best[:]
        picks = {}
        for j in range(n):
            s = score(toks, heard, j) if toks else 0.0
            if s >= THRESHOLD and best[j] + s > new[j + 1]:
                new[j + 1] = best[j] + s
                picks[j] = s
        for j in range(1, n + 1):    # keep prefix maximum
            new[j] = max(new[j], new[j - 1])
        choice.append((picks, new))
        best = new
    # backtrack
    found = [None] * len(cues)
    j = n
    for c in range(len(cues) - 1, -1, -1):
        picks, tot = choice[c]
        prev = choice[c - 1][1] if c else [0.0] * (n + 1)
        while j > 0 and tot[j] == tot[j - 1]:
            j -= 1
        if j > 0 and (j - 1) in picks and abs(prev[j - 1] + picks[j - 1] - tot[j]) < 1e-9:
            found[c] = (j - 1, picks[j - 1])
            j -= 1
        # else: cue unmatched, same j carries to the previous cue
    return found


def main():
    args = sys.argv[1:]
    model = "small"
    if "--model" in args:
        k = args.index("--model")
        model = args[k + 1]
        del args[k:k + 2]
    audio, cues_path, out_path = map(Path, args)
    cues = json.loads(cues_path.read_text())
    words = transcribe(audio, out_path.with_suffix(".words.json"), model)
    heard = [(norm(w["w"]) or [""])[0] for w in words]

    found = align(cues, heard)
    times = [None] * len(cues)
    times[0] = 0.0
    for c, f in enumerate(found):
        if f and c:
            times[c] = max(0.0, words[f[0]]["start"] - LEAD)
    # fill gaps: interpolate between known neighbours; after the last one, 2s apart
    known = [c for c, t in enumerate(times) if t is not None]
    for c in range(len(cues)):
        if times[c] is None:
            a = max(k for k in known if k < c)
            later = [k for k in known if k > c]
            if later:
                b = later[0]
                times[c] = times[a] + (times[b] - times[a]) * (c - a) / (b - a)
            else:
                times[c] = times[a] + 2.0 * (c - a)
    for c in range(1, len(times)):
        times[c] = max(times[c], times[c - 1] + MIN_GAP)

    timeline = []
    for c, cue in enumerate(cues):
        f = found[c]
        heard_txt = " ".join(w["w"] for w in words[f[0]:f[0] + len(norm(cue["text"])) + 2]) if f else ""
        timeline.append({"slide": cue["slide"], "step": cue["step"], "t": round(times[c], 2),
                         "found": bool(f) or c == 0, "text": cue["text"], "heard": heard_txt, **({"sfx": cue["sfx"]} if "sfx" in cue else {})})
    out_path.write_text(json.dumps(timeline, ensure_ascii=False, indent=1))

    miss = sum(not e["found"] for e in timeline)
    for e in timeline:
        m, s = divmod(e["t"], 60)
        flag = "  " if e["found"] else "~ "
        print(f"{flag}{int(m):02d}:{s:05.2f}  {e['slide']:>2}.{e['step']:<2} {e['text'][:45]:45}  {e['heard'][:40]}")
    print(f"\n{len(timeline) - miss}/{len(timeline)} found; ~ = interpolated. Edit 't' in {out_path} to fix.")


if __name__ == "__main__":
    main()
