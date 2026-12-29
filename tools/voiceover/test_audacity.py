# Self-check for audacity.py: a hand-made project with a trimmed clip and a gap comes out sample-exact.
#   python3 test_audacity.py
import sqlite3, struct, subprocess, tempfile
from pathlib import Path
import audacity

names = ['project', 'wavetrack', 'waveclip', 'sequence', 'waveblock', 'rate', 'offset', 'trimLeft', 'trimRight', 'blockid', 'clipStretchRatio']
N = {n: i for i, n in enumerate(names)}
dic = b'\x00\x01' + b''.join(struct.pack('<BHH', 15, i, len(n)) + n.encode() for n, i in N.items())
start, end = (lambda n: struct.pack('<BH', 1, N[n])), (lambda n: struct.pack('<BH', 2, N[n]))
dbl, num = (lambda n, v: struct.pack('<BHdi', 10, N[n], v, 8)), (lambda n, v: struct.pack('<BHq', 7, N[n], v))
clip = lambda off, l, r, b: (start('waveclip') + dbl('offset', off) + dbl('trimLeft', l) + dbl('trimRight', r) + dbl('clipStretchRatio', 1)
                             + start('sequence') + start('waveblock') + num('blockid', b) + end('waveblock') + end('sequence') + end('waveclip'))
track = lambda: start('wavetrack') + dbl('rate', 8000) + clip(0, 0, 0, 2) + clip(1.5, .5, .25, 1) + end('wavetrack')
raw = struct.pack('<BI', 12, 3) + b'xml'

with tempfile.TemporaryDirectory() as d:
    db, out = Path(d) / 'p.aup4', Path(d) / 'o.wav'
    def save(doc):
        db.unlink(missing_ok=True)
        c = sqlite3.connect(db)
        for t in ('autosave', 'project'): c.execute(f'create table {t}(id integer primary key, dict blob, doc blob)')
        c.execute('create table sampleblocks(blockid integer primary key, sampleformat int, samples blob)')
        c.execute('insert into autosave values(1,?,?)', (dic, doc))
        for b, v in ((1, .25), (2, .5)): c.execute('insert into sampleblocks values(?,?,?)', (b, audacity.FLOAT, struct.pack('<8000f', *[v] * 8000)))
        c.commit(); c.close()
    save(raw + start('project') + track() + end('project'))
    audacity.main(str(out), db)
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', out, '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    # clip 2 (block 1): 1 s trimmed to 0.25 s, heard from 2.0 s; silence from 1 s to 2 s
    assert struct.unpack(f'<{len(pcm) // 4}f', pcm) == (.5,) * 8000 + (0,) * 8000 + (.25,) * 2000
    save(raw + start('project') + track() + track() + end('project'))
    try: audacity.main(str(out), db); raise AssertionError('two tracks accepted')
    except SystemExit: pass
print('audacity ok')
