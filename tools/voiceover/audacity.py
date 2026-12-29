#!/usr/bin/env python3
"""Export the voice from an Audacity project without touching Audacity (works while it is open and unsaved).

    python3 audacity.py <out.wav> [project.aup3|.aup4|.aup4unsaved]

Without a project it takes the newest unsaved one of the Flatpak Audacity 4. Reads a copy of the
SQLite file. Track gain, effects and envelopes are not applied.
shortcut: one mono, unstretched float track; anything else stops with a message, export it by hand.
"""
import shutil, sqlite3, struct, subprocess, sys, tempfile
from pathlib import Path

SESSION = Path.home() / '.var/app/org.audacityteam.Audacity/data/Audacity/Audacity4/SessionData'
FLOAT = 262159


def events(dic, doc):
    """Audacity's binary XML -> (kind, name, value). Text is latin1/utf-16/utf-32 by the char size in the dict."""
    names, enc = {}, 'latin1'
    for b in (dic, doc):
        i = 0
        def rd(f):
            nonlocal i
            v = struct.unpack_from('<' + f, b, i); i += struct.calcsize('<' + f); return v
        while i < len(b):
            op = rd('B')[0]
            if op == 0: enc = {1: 'latin1', 2: 'utf-16le', 4: 'utf-32le'}[rd('B')[0]]
            elif op == 15: k, n = rd('HH'); names[k] = b[i:i + n].decode(enc); i += n
            elif op in (1, 2): yield ('start', 'end')[op - 1], names[rd('H')[0]], None
            elif op == 3: k, n = rd('HI'); yield 'attr', names[k], b[i:i + n].decode(enc); i += n
            elif op in (4, 6): k, v = rd('Hi'); yield 'attr', names[k], v
            elif op == 5: k, v = rd('HB'); yield 'attr', names[k], v
            elif op == 7: k, v = rd('Hq'); yield 'attr', names[k], v
            elif op == 8: k, v = rd('HI'); yield 'attr', names[k], v
            elif op == 9: k, v, _ = rd('Hfi'); yield 'attr', names[k], v
            elif op == 10: k, v, _ = rd('Hdi'); yield 'attr', names[k], v
            elif op in (11, 12): n = rd('I')[0]; i += n
            else: sys.exit(f'unknown project format (opcode {op}); export the WAV from Audacity')


def main(out, project=None):
    if not project:
        found = sorted(SESSION.glob('*.aup*unsaved'), key=lambda p: p.stat().st_mtime)
        if not found: sys.exit(f'no unsaved project in {SESSION}; pass the project path')
        project = found[-1]
    project = Path(project)
    print('project:', project)
    with tempfile.TemporaryDirectory() as d:
        db = Path(d) / 'p.db'
        shutil.copy(project, db)
        wal = Path(str(project) + '-wal')
        if wal.exists(): shutil.copy(wal, str(db) + '-wal')
        c = sqlite3.connect(db)
        row = c.execute('select dict,doc from autosave').fetchone() or c.execute('select dict,doc from project').fetchone()
        if not row: sys.exit('project has no saved state yet')
        tracks, stack = [], []
        for kind, name, v in events(*row):
            if kind == 'start':
                stack.append(name)
                if name == 'wavetrack': tracks.append({'clips': []})
                elif name == 'waveclip': tracks[-1]['clips'].append({'blocks': []})
            elif kind == 'end': stack.pop()
            elif stack[-1] == 'wavetrack': tracks[-1][name] = v
            elif stack[-1] == 'waveclip': tracks[-1]['clips'][-1][name] = v
            elif stack[-1] == 'waveblock' and name == 'blockid': tracks[-1]['clips'][-1]['blocks'].append(v)
        if len(tracks) != 1: sys.exit(f'{len(tracks)} tracks/channels, expected 1 mono track; export the WAV from Audacity')
        rate = float(tracks[0]['rate'])
        pcm = bytearray()
        for k in sorted(tracks[0]['clips'], key=lambda k: float(k['offset']) + float(k.get('trimLeft', 0))):
            if abs(float(k.get('clipStretchRatio', 1)) - 1) > 1e-6: sys.exit('stretched clip; export the WAV from Audacity')
            raw = bytearray()
            for b in k['blocks']:
                hit = c.execute('select sampleformat,samples from sampleblocks where blockid=?', (b,)).fetchone()
                if not hit or hit[0] != FLOAT: sys.exit(f'block {b} is missing, silent or not 32-bit float; export the WAV from Audacity')
                raw += hit[1]
            l, r = (round(float(k.get(t, 0)) * rate) * 4 for t in ('trimLeft', 'trimRight'))
            at = round((float(k['offset']) + float(k.get('trimLeft', 0))) * rate) * 4
            pcm += bytes(max(0, at - len(pcm))) + raw[l:len(raw) - r]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(int(rate)), '-ac', '1', '-i', '-',
                        '-c:a', 'pcm_s24le', out], input=bytes(pcm), check=True)
        print(f"{len(tracks[0]['clips'])} clip(s), {len(pcm) / 4 / rate:.2f}s -> {out}")


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(*sys.argv[1:3])
