# Self-check for trim.py: a noise burst between silences is a breath, a vowel is not; cut shifts times.
#   .venv/bin/python test_trim.py
import json, os, tempfile, wave
import numpy as np
import trim

sr = 16000
t = np.arange(sr) / sr
vowel = 0.3 * np.sign(np.sin(2 * np.pi * 150 * t)) * np.hanning(sr)        # voiced, harmonic
rng = np.random.default_rng(0)
noise = rng.normal(0, 1, sr // 2)
noise = np.convolve(noise, np.ones(4) / 4, 'same') - np.convolve(noise, np.ones(40) / 40, 'same')  # ~400-4000 Hz band
noise = 0.08 * noise / np.abs(noise).max() * np.hanning(len(noise))
sil = np.zeros(sr // 2)
sig = np.concatenate([vowel, sil, noise, sil, vowel])                      # breath at 1.5-2.0 s

found = trim.breaths(sig.astype(np.float32))
assert len(found) == 1 and 1.4 < found[0]['s'] < 1.7 and 1.8 < found[0]['e'] < 2.1, found

d = tempfile.mkdtemp()
src, dst, tl = (os.path.join(d, n) for n in ('in.wav', 'out.wav', 'tl.json'))
w = wave.open(src, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((sig * 32767).astype(np.int16).tobytes()); w.close()
json.dump([{'t': 0}, {'t': 1.0}, {'t': 2.6}], open(tl, 'w'))
trim.cut(src, dst, [(found[0]['s'], found[0]['e'])], [tl], pad=0.2)
ts = [x['t'] for x in json.load(open(tl))]
removed = len(sig) / sr - wave.open(dst).getnframes() / sr
assert ts[:2] == [0, 1.0] and abs((2.6 - ts[2]) - removed) < 0.02, (ts, removed)
print('trim ok', found, ts, round(removed, 2))

json.dump([{'t': 0}, {'t': 1.0}, {'t': 2.6}], open(tl, 'w'))
trim.insert(src, dst, [(1.25, 2.0)], [tl])                                 # 2 s of silence in the first gap
assert [x['t'] for x in json.load(open(tl))] == [0, 1.0, 4.6]
assert abs(wave.open(dst).getnframes() / sr - len(sig) / sr - 2.0) < 0.001
print('insert ok')
