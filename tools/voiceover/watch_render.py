#!/usr/bin/env python3
"""Print a detached deck.mjs render's progress once a minute, until it exits.

    python3 watch_render.py "out/<deck>"        # reads render.pid and render.log there
"""
import os, re, sys, time
from pathlib import Path

D = Path(sys.argv[1])
pid = int((D / 'render.pid').read_text())
log = D / 'render.log'
t0, d0 = time.time(), None


def alive(p):
    try:
        os.kill(p, 0)
        return True
    except OSError:
        return False


def progress():
    txt = log.read_text(errors='replace').replace('\r', '\n') if log.exists() else ''
    m = re.findall(r'(\d+)s / (\d+)s', txt)
    if not m:
        return None, txt
    done, total = map(int, m[-1])
    return (done, total), txt


while alive(pid):
    p, _ = progress()
    mins = (time.time() - t0) / 60
    if p:
        done, total = p
        d0 = done if d0 is None else d0
        rate = (done - d0) / mins if mins > 0.5 else 0  # video seconds per wall minute, measured since start of watch
        eta = f'{(total - done) / rate:.0f} min' if rate else '?'
        print(f'{time.strftime("%H:%M")}  {done}/{total}s  {100 * done / total:.0f}%  eta {eta}', flush=True)
    else:
        print(f'{time.strftime("%H:%M")}  starting...', flush=True)
    time.sleep(60)

p, txt = progress()
tail = txt.strip().splitlines()[-1:] or ['']
ok = '-> ' in txt and not re.search(r'Error|error', txt)
print(('DONE ' if ok else 'FAILED ') + tail[0], flush=True)
sys.exit(0 if ok else 1)
