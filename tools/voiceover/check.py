#!/usr/bin/env python3
"""Gate for a finished video: exits 1 and lists every rule that fails.

    python3 check.py before <deck.html> <timeline.json> <voice.wav> [--doc]   # deck.mjs (full render) and final.sh run it
    python3 check.py after <video.mp4> <voice.wav>                            # on the file you deliver

--doc = documentary: gaps up to 9 s instead of 5 s, and no answer rule (the film answers at the end).
check.json, next to the timeline, holds what only the builder knows; keys are "slide.step":
    {"answer": "6.1",                                step where the title's question or promise is paid
     "allow": {"3.2": "clip plays alone, 8 s"},      step held longer than the limit, and why
     "still": {"6": "one word, the pause is the point"}}   slide where only words come in, and why (acts.mjs finds them)
"""
import json, re, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
LUFS, LUFS_TOL, ANSWER_BY = -14, 1.5, 180
mmss = lambda s: f'{int(s // 60)}:{s % 60:04.1f}'
name = lambda e: f"{e['slide']}.{e['step']}"


def timeline_errors(tl, cues, dur, cfg, doc=False):
    """tl and cues: lists of {slide, step, ...}; dur: voice length in seconds."""
    if not tl: return ['timeline is empty']
    errs, limit, allow = [], 9 if doc else 5, cfg.get('allow', {})
    a, b = [name(e) for e in tl], [name(e) for e in cues]
    if a != b:
        i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
        errs.append(f'deck and timeline steps differ from position {i + 1}: timeline {a[i:i + 1]}, deck {b[i:i + 1]} ({len(a)} vs {len(b)} steps)')
    for x, y in zip(tl, tl[1:]):
        gap = y['t'] - x['t']
        if gap <= 0: errs.append(f"{name(y)} at {mmss(y['t'])} is not after {name(x)} at {mmss(x['t'])}")
        if gap > limit and not str(allow.get(name(x), '')).strip():
            errs.append(f"{name(x)} at {mmss(x['t'])}: nothing changes for {gap:.1f} s (limit {limit}); add a step, or a reason in check.json allow")
    if tl[-1]['t'] >= dur: errs.append(f"last step at {mmss(tl[-1]['t'])} is past the end of the voice ({mmss(dur)})")
    if not doc:
        t = next((e['t'] for e in tl if name(e) == cfg.get('answer')), None)
        if t is None: errs.append(f"check.json answer is {cfg.get('answer')!r}: set the slide.step where the title is answered")
        elif t >= ANSWER_BY: errs.append(f"title answered at {mmss(t)} (step {cfg['answer']}), must be before {mmss(ANSWER_BY)}")
    return errs


def still_errors(still, cfg):
    """still: slides from acts.mjs, where words only come in and nothing acts out the sentence."""
    why = cfg.get('still', {})
    return [f"slide {s['slide']} only shows words ({s['text']!r}): make something act out the sentence, or give a reason in check.json still"
            for s in still if not str(why.get(str(s['slide']), '')).strip()]


def run(*cmd): return subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL)


def duration(f, stream=None):
    sel = ['-select_streams', stream, '-show_entries', 'stream=duration'] if stream else ['-show_entries', 'format=duration']
    r = run('ffprobe', '-v', 'error', *sel, '-of', 'csv=p=0', str(f))
    try: return float(r.stdout.split()[0])
    except (IndexError, ValueError): sys.exit(f'CHECK FAILED: no {stream or "readable"} duration in {f} {r.stderr.strip()}')


def loudness_errors(f):
    out = run('ffmpeg', '-nostdin', '-hide_banner', '-i', str(f), '-vn', '-af', 'ebur128', '-f', 'null', '-').stderr
    m = re.findall(r'I:\s+(-?[\d.]+|-inf) LUFS', out)
    if not m: return [f'could not measure the loudness of {f}']
    return [] if abs(float(m[-1]) - LUFS) <= LUFS_TOL else [f'loudness {m[-1]} LUFS, must be {LUFS} ±{LUFS_TOL}']


def before(deck, tl_path, voice, doc):
    cfg_path = Path(tl_path).parent / 'check.json'
    cfg = json.loads(cfg_path.read_text()) if cfg_path.exists() else {}
    with tempfile.TemporaryDirectory() as d:
        r = run('node', str(HERE / 'deck.mjs'), 'cues', str(deck), f'{d}/cues.json')
        if r.returncode: return ['could not open the deck: ' + r.stderr.strip()[-300:]]
        cues = json.loads(Path(d, 'cues.json').read_text())
    still = []
    if not doc:
        r = run('node', str(HERE / 'acts.mjs'), str(deck))
        if r.returncode: return ['acts.mjs could not read the deck: ' + r.stderr.strip()[-300:]]
        still = json.loads(r.stdout)
    for k, why in {**cfg.get('allow', {}), **cfg.get('still', {})}.items(): print(f'allowed: {k} {why}')
    return timeline_errors(json.loads(Path(tl_path).read_text()), cues, duration(voice), cfg, doc) + still_errors(still, cfg) + loudness_errors(voice)


def after(mp4, voice):
    v, a, want = duration(mp4, 'v:0'), duration(mp4, 'a:0'), duration(voice)
    errs = []
    if not want - .5 <= v <= want + 8: errs.append(f'video is {mmss(v)}, voice is {mmss(want)}')
    if abs(v - a) > 1.5: errs.append(f'picture is {mmss(v)} but sound is {mmss(a)}')
    r = run('ffmpeg', '-nostdin', '-v', 'error', '-i', str(mp4), '-f', 'null', '-')
    if r.returncode or r.stderr.strip(): errs.append('decode: ' + (r.stderr.strip()[:300] or f'exit {r.returncode}'))
    return errs + loudness_errors(mp4)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '--doc']
    if len(args) == 4 and args[0] == 'before': errs = before(*args[1:], doc='--doc' in sys.argv)
    elif len(args) == 3 and args[0] == 'after': errs = after(*args[1:])
    else: sys.exit(__doc__)
    if errs: sys.exit(f'CHECK FAILED ({len(errs)}):\n  ' + '\n  '.join(errs))
    print(f'check {args[0]}: ok')
