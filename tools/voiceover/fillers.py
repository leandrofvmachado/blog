"""Find and cut filler sounds ("é...", "hum") from a cleaned voiceover.

    .venv/bin/python fillers.py list <voice.wav>
        Transcribes with a prompt that makes Whisper write hesitations out (cached as
        <voice>.fillers.json) and prints each filler-like word with duration, gaps and context.
        Pick only real fillers: drawn-out or next to a pause, not the verb "é".
    .venv/bin/python fillers.py cut <voice.wav> <out.wav> <timeline.json> <start> [<start> ...]
        Cuts each picked word (by its start time from `list`) at the quietest point around it,
        joins with 15 ms crossfades, and shifts every "t" in the timeline (backup: .before-cuts.json).
        Pass - as timeline when cutting before the sync (nothing to shift).
"""
import json
import re
import sys
import wave
from pathlib import Path

import numpy as np

FILLERS = {'é', 'éé', 'ééé', 'eh', 'ehh', 'hum', 'hmm', 'hã', 'ã', 'ahn', 'uh'}


def words_of(voice):
    cache = Path(voice).with_suffix('.fillers.json')
    if cache.exists():
        return json.loads(cache.read_text())
    from faster_whisper import WhisperModel
    m = WhisperModel('medium', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(voice, language='pt', word_timestamps=True, vad_filter=False,
                           initial_prompt="Então, é... é, tipo, éé, hum, eu acho que, é... né, é isso.",
                           condition_on_previous_text=False)
    out = [{'w': w.word.strip(), 'start': round(w.start, 3), 'end': round(w.end, 3)} for s in segs for w in s.words]
    cache.write_text(json.dumps(out, ensure_ascii=False))
    return out


def list_(voice):
    w = words_of(voice)
    n = 0
    for i, x in enumerate(w):
        if re.sub(r'[^\wé]', '', x['w'].lower()) not in FILLERS:
            continue
        n += 1
        gp = x['start'] - w[i - 1]['end'] if i else 9
        gn = w[i + 1]['start'] - x['end'] if i + 1 < len(w) else 9
        ctx = ' '.join(y['w'] for y in w[max(0, i - 4):i]) + ' [[' + x['w'] + ']] ' + ' '.join(y['w'] for y in w[i + 1:i + 5])
        print(f"{x['start']:8.2f}  {int(x['start'] // 60):02d}:{x['start'] % 60:05.2f} dur={x['end'] - x['start']:.2f} gap<{gp:.2f} gap>{gn:.2f}  {ctx}")
    print(f"{n} filler-like words")


def cut(voice, out_path, tl_path, picks):
    W = words_of(voice)
    with wave.open(voice) as f:
        sr, ch = f.getframerate(), f.getnchannels()
        a = np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(np.float32).reshape(-1, ch)
    hop = int(sr * 0.01)
    rms = np.sqrt(np.convolve((a ** 2).mean(1), np.ones(hop) / hop, 'same'))

    def quiet(t0, t1):
        i0, i1 = int(t0 * sr), int(t1 * sr)
        return (i0 + int(np.argmin(rms[i0:i1:hop // 4])) * (hop // 4)) / sr

    cuts = []
    for p in sorted(picks):
        w = min(W, key=lambda x: abs(x['start'] - p))
        assert abs(w['start'] - p) < 0.02, f'no word starts at {p}'
        cuts.append((quiet(w['start'] - 0.15, w['start'] + 0.08), quiet(w['end'] - 0.08, w['end'] + 0.15)))
    xf = int(sr * 0.015)
    r = np.linspace(0, 1, xf)[:, None]
    out = a[:int(cuts[0][0] * sr)]
    for (s, e), nxt in zip(cuts, [c[0] for c in cuts[1:]] + [len(a) / sr]):
        seg = a[int(e * sr):int(nxt * sr)]
        out = np.concatenate([out[:-xf], out[-xf:] * (1 - r) + seg[:xf] * r, seg[xf:]])
    with wave.open(out_path, 'w') as f:
        f.setnchannels(ch); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes(np.clip(out, -32768, 32767).astype(np.int16).tobytes())

    print(f"{len(cuts)} cuts, removed {sum(e - s for s, e in cuts):.2f}s, length {len(out) / sr:.2f}s")
    if tl_path == '-':
        return
    tl = json.loads(Path(tl_path).read_text())
    Path(tl_path).with_suffix('.before-cuts.json').write_text(json.dumps(tl, ensure_ascii=False, indent=1))
    for ev in tl:
        ev['t'] = round(ev['t'] - sum(min(e, max(s, ev['t'])) - s for s, e in cuts if ev['t'] > s), 2)
    assert all(b['t'] > a_['t'] for a_, b in zip(tl, tl[1:])), 'timeline order broke'
    Path(tl_path).write_text(json.dumps(tl, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    mode, *args = sys.argv[1:] or ["help"]
    if mode == 'list':
        list_(args[0])
    elif mode == 'cut':
        cut(args[0], args[1], args[2], [float(x) for x in args[3:]])
    else:
        sys.exit(__doc__)
