#!/usr/bin/env python3
"""Mix the deck's own clip audio (and one-off sounds) under the voice: deck.mjs renders silent frames.

    python3 clips.py <deck.html> <timeline.json> <mix.wav> <out.wav> [--level -28] [--loud 1=-19 ...] [--sfx fah.wav@20.6=-9 ...]

Follows the template's rule: every step restarts the slide's active clip from 0. Clips are set to --level
LUFS (14 dB under a -14 voice). --loud raises the clips of one slide, for places where the voice stops.
--sfx adds a sound at a time, with a gain in dB.
"""
import argparse, json, re, subprocess
from pathlib import Path


def active(slide, st):
    src = None
    for v in re.findall(r'<video[^>]*>', slide):
        at = lambda k: re.search(rf'{k}="([^"]+)"', v)
        s, o = at('data-step'), at('data-out')
        if (int(s[1]) if s else 0) <= st and not (o and st >= int(o[1])): src = at('src')[1]
    return src


def lufs(f):
    log = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', log)[-1])


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for a in ('deck', 'timeline', 'mix', 'out'): ap.add_argument(a)
ap.add_argument('--level', type=float, default=-28)
ap.add_argument('--loud', action='append', default=[])
ap.add_argument('--sfx', action='append', default=[])
o = ap.parse_args()
loud = {int(k): float(v) for k, v in (x.split('=') for x in o.loud)}
slides = [s.split('</section>')[0] for s in re.split(r'<section class="slide', Path(o.deck).read_text())[1:]]  # the page script after the last slide mentions <video> too
tl = sorted(json.loads(Path(o.timeline).read_text()), key=lambda e: e['t'])
ins, fl, level = ['-i', o.mix], [], {}


def add(src, filters, t):
    ins.extend(['-i', str(src)])
    fl.append(f'[{len(fl) + 1}:a]aresample=48000,aformat=channel_layouts=mono,{filters},adelay={int(t * 1000)}:all=1[c{len(fl)}]')


for e, nxt in zip(tl, tl[1:] + [{'t': tl[-1]['t'] + 20}]):
    src = active(slides[e['slide'] - 1], e['step'])
    if not src: continue
    f, n = str(Path(o.deck).parent / src), nxt['t'] - e['t']
    level.setdefault(f, lufs(f))
    g = 10 ** ((loud.get(e['slide'], o.level) - level[f]) / 20)
    print(f"{e['t']:7.2f} {n:6.2f}s  slide {e['slide']}.{e['step']}  {Path(f).name}  gain {g:.2f}")
    add(f, f'atrim=0:{n:.3f},afade=t=out:st={max(0, n - .3):.3f}:d=0.3,volume={g:.3f}', e['t'])
for x in o.sfx:
    f, rest = x.rsplit('@', 1); t, db = map(float, rest.split('='))
    add(f, f'volume={db}dB', t)
assert fl, 'no clips and no sounds: nothing to mix'
fl.append(''.join(f'[c{k}]' for k in range(len(fl))) + f'amix=inputs={len(fl)}:normalize=0[cl]')
fl.append('[0:a]aformat=channel_layouts=mono[v];[v][cl]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89:level=false[o]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[o]', '-ar', '48000', '-c:a', 'pcm_s16le', o.out], check=True)
