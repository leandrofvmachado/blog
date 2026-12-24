"""YouTube auto-VTT -> deduped text with [mm:ss] every ~15s; prints fillers per minute."""
import re, sys

FILLERS = {"né": r"\bné\b", "eh/ah": r"\b(eh|ah|ãh|hã)\b", "cara": r"\bcara\b"}

for f in sys.argv[1:]:
    out, seen, t0, cur = [], set(), -99, 0
    for line in open(f, encoding="utf-8"):
        m = re.match(r"(\d+):(\d+):(\d+)\.\d+ -->", line)
        if m:
            cur = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3])
            continue
        line = re.sub(r"<[^>]+>", "", line).strip()
        # auto-captions repeat each line in the next cue
        if not line or line.startswith(("WEBVTT", "Kind:", "Language:")) or line in seen:
            continue
        seen.add(line)
        if cur - t0 >= 15:
            out.append(f"\n[{cur // 60:02d}:{cur % 60:02d}] ")
            t0 = cur
        out.append(line + " ")
    text = "".join(out)
    open(re.sub(r"\.[\w-]+\.vtt$", ".txt", f), "w", encoding="utf-8").write(text)
    mins = max(cur / 60, 1)
    low = text.lower()
    counts = " ".join(f"{k}={len(re.findall(p, low)) / mins:.1f}/min" for k, p in FILLERS.items())
    print(f"{f}: {mins:.1f} min, {counts}, noise tags={len(re.findall(r'\[[^\]\d]+\]', low))}")
