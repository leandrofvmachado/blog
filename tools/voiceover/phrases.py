#!/usr/bin/env python3
"""Set each step's time from a phrase the author says. For decks of clips and images, where sync.py finds few cues.

    python3 phrases.py <timeline.json> <phrases.json>

phrases.json: {"1.1": "e alguns momentos", "2.0": "que aconteceu", ...} keyed slide.step. Words come from
<timeline>.words.json (written by sync.py); the match ignores accents and word endings and walks forward.
Writes nothing if any phrase is missing. Prints the gap before each step; long gaps need motion.
"""
import json, re, sys, unicodedata
from pathlib import Path


def norm(s):
    s = unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9 ]', '', s)


def place(tl, words, phrases):
    ws, t, missing = [(norm(w['w']), w['start']) for w in words], 0, []
    for x in tl:
        key = f"{x['slide']}.{x['step']}"
        if key == '1.0': x['t'] = 0; continue
        p = [w[:max(3, len(w) - 2)] for w in norm(phrases.get(key, '')).split()]
        hit = next((s for i, (_, s) in enumerate(ws) if p and s >= t and i + len(p) <= len(ws)
                    and all(ws[i + k][0].startswith(w) for k, w in enumerate(p))), None)
        if hit is None: missing.append(f"{key} {phrases.get(key, '(no phrase)')!r} after {t:.1f}s"); continue
        x['t'] = t = round(max(t + .3, hit - .15), 2)
        x['found'], x['heard'] = True, phrases[key]
    return missing


if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    f = Path(sys.argv[1])
    tl = json.loads(f.read_text())
    missing = place(tl, json.loads(f.with_suffix('.words.json').read_text()), json.loads(Path(sys.argv[2]).read_text()))
    if missing: sys.exit('not found:\n  ' + '\n  '.join(missing))
    f.write_text(json.dumps(tl, ensure_ascii=False, indent=1))
    prev = 0
    for x in tl:
        g = x['t'] - prev; prev = x['t']
        print(f"{x['slide']:2}.{x['step']} {int(x['t'] // 60)}:{x['t'] % 60:05.2f} gap {g:4.1f}{' !' if g > 5 else '  '} {x.get('heard', '')}")
