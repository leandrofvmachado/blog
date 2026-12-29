"""Find sniffs/hard breaths and cut time ranges from a voiceover, shifting timelines to match.

  .venv/bin/python trim.py breaths <voice.wav> [out.json]
      List sniffs: unvoiced noisy bursts (no pitch, 1-3.6 kHz, spectrally flat) with near-silence
      on both sides. Works inside Whisper word spans too, so breaths Whisper glued onto a word are found.
  .venv/bin/python trim.py insert <in.wav> <out.wav> [--shift f.json ...] <at=seconds> ...
      Silence at the quietest point near `at`, so a clip can play alone; shifts the files like cut.
  .venv/bin/python trim.py cut <in.wav> <out.wav> [--pad s] [--shift f.json ...] <start-end | breaths.json> ...
      Cut each range (edges snapped to the quietest 20 ms within 0.15 s, 15 ms fades).
      --pad leaves that much silence in each cut (0.2 for breaths, so phrases don't run together).
      Every --shift JSON (timeline.json, words.json) gets its times moved: keys t, start, s, e.
"""
import json, subprocess, sys, wave
import numpy as np

SR = 16000


def load16k(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def frames(a, hop=160, win=640):
    """Per 10 ms: rms dB, voicing (autocorr peak, pitch 75-400 Hz), spectral centroid, flatness."""
    fr = np.lib.stride_tricks.sliding_window_view(a, win)[::hop]
    fr = fr - fr.mean(1, keepdims=True)
    rms = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    F = np.fft.rfft(fr * np.hanning(win), 2 * win, axis=1)
    ac = np.fft.irfft(np.abs(F) ** 2, axis=1)[:, :win]
    voi = (ac[:, SR // 400:SR // 75] / (ac[:, :1] + 1e-9)).max(1)
    P = np.abs(np.fft.rfft(fr * np.hanning(win), axis=1)) ** 2 + 1e-12
    f = np.fft.rfftfreq(win, 1 / SR)
    cent = (P * f).sum(1) / P.sum(1)
    flat = np.exp(np.log(P).mean(1)) / P.mean(1)
    return rms, voi, cent, flat


def breaths(a):
    rms, voi, cent, flat = frames(a)
    # vowels are flat < 0.01; 's'/'x' sit above 3.6 kHz; breath voicing reads noisy (0.2-0.6)
    hit = (rms > -40) & (voi < 0.6) & (flat > 0.05) & (cent > 1000) & (cent < 3600)
    quiet = rms < -38
    out, j, n = [], 0, len(hit)
    while j < n:
        if not hit[j]:
            j += 1; continue
        k = j
        while k < n and (hit[k] or hit[k + 1:k + 4].any()):   # bridge holes up to 30 ms
            k += 1
        # a breath ends or starts in near-silence within 150 ms (it can follow an 's' directly)
        before, after = quiet[max(0, j - 15):j], quiet[k:k + 15]
        loud = rms[j:k].max() > -20      # loud bursts after a vowel are 'ch'/'x' word endings (cache)
        if k - j >= 15 and (before.any() if loud else (before.any() or after.any())):
            s = j - len(before) + np.where(before)[0][-1] + 1 if before.any() else j
            e = k + np.where(after)[0][0] if after.any() else k
            out.append({'s': round(s / 100, 2), 'e': round((e + 4) / 100, 2), 'peak': round(float(rms[j:k].max()), 1),
                        'cent': int(np.median(cent[j:k]))})
        j = k
    return out


def cut(src, dst, ranges, shift_files, pad=0.0):
    w = wave.open(src); sr, ch = w.getframerate(), w.getnchannels()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch).astype(np.float32)
    mono, win, fade = a.mean(1), int(.02 * sr), int(.015 * sr)

    def snap(t):
        c = int(t * sr)
        cands = range(max(0, c - int(.15 * sr)), min(len(a) - win, c + int(.15 * sr)), win // 2)
        return min(cands, key=lambda i: (mono[i:i + win] ** 2).mean()) + win // 2

    real, out, pos = [], [], 0
    for s, e in sorted(ranges):
        s, e = (0 if s <= 0 else snap(s)), snap(e)
        if s <= pos or e <= s:
            continue
        seg = a[pos:s].copy()
        if len(seg) > fade: seg[-fade:] *= np.linspace(1, 0, fade)[:, None]
        nxt = min(len(a), e + fade); a[e:nxt] *= np.linspace(0, 1, nxt - e)[:, None]
        n = 0 if s == 0 else int(pad * sr)          # silence left in place of the cut (never at the start)
        out += [seg, np.zeros((n, ch), np.float32)]; pos = e; real.append((s / sr, e / sr, n / sr))
    out.append(a[pos:])
    res = np.concatenate(out)
    o = wave.open(dst, 'wb'); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(sr)
    o.writeframes(np.clip(res, -32768, 32767).astype(np.int16).tobytes())

    def m(t):
        d = 0.0
        for s, e, p in real:
            if t >= e: d += e - s - p
            elif t > s: return round(s - d, 2)
        return round(t - d, 2)

    for f in shift_files:
        data = json.load(open(f))
        for x in data:
            for k in ('t', 'start', 's', 'e'):
                if k in x and isinstance(x[k], (int, float)) and not (k == 't' and x[k] == 0):
                    x[k] = m(x[k])
        if any('t' in x for x in data):
            ts = [x['t'] for x in data]
            assert all(p < q for p, q in zip(ts, ts[1:])), f'{f}: timeline no longer increasing'
        json.dump(data, open(f, 'w'), ensure_ascii=False, indent=1)
    print(f'{len(real)} cuts, removed {sum(e - s - p for s, e, p in real):.2f}s, length {len(a) / sr:.2f} -> {len(res) / sr:.2f}s')



def insert(src, dst, gaps, shift_files):
    """Put silence into the voice (a clip plays alone there); everything after each spot moves later."""
    w = wave.open(src); sr, ch = w.getframerate(), w.getnchannels()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch)
    p2, win = a.astype(np.float32).mean(1) ** 2, int(.02 * sr)
    real, out, pos = [], [], 0
    for t, length in sorted(gaps):
        c = int(t * sr)
        cands = range(max(0, c - int(.15 * sr)), min(len(a) - win, c + int(.15 * sr)), win // 2)
        i = min(cands, key=lambda i: p2[i:i + win].mean()) + win // 2
        out += [a[pos:i], np.zeros((int(length * sr), ch), np.int16)]; pos = i; real.append((i / sr, length))
    res = np.concatenate(out + [a[pos:]])
    o = wave.open(dst, 'wb'); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(sr)
    o.writeframes(res.tobytes())
    for f in shift_files:
        data = json.load(open(f))
        for x in data:
            for k in ('t', 'start', 'end', 's', 'e'):
                if k in x and isinstance(x[k], (int, float)): x[k] = round(x[k] + sum(n for s, n in real if x[k] > s), 3)
        json.dump(data, open(f, 'w'), ensure_ascii=False, indent=1)
    print(f'inserted {[(round(s, 2), n) for s, n in real]}, length {len(a) / sr:.2f} -> {len(res) / sr:.2f}s')


if __name__ == '__main__':
    cmd, *args = sys.argv[1:]
    if cmd == 'breaths':
        found = breaths(load16k(args[0]))
        out = args[1] if len(args) > 1 else args[0].rsplit('.', 1)[0] + '.breaths.json'
        json.dump(found, open(out, 'w'), indent=1)
        for b in found: print(f"{b['s']:8.2f}-{b['e']:8.2f}  {b['e'] - b['s']:.2f}s  peak {b['peak']:6.1f}  cent {b['cent']}")
        print(f'{len(found)} breaths -> {out}')
    elif cmd == 'cut':
        src, dst, *rest = args
        shifts, ranges, pad = [], [], 0.0
        while rest:
            x = rest.pop(0)
            if x == '--shift': shifts.append(rest.pop(0))
            elif x == '--pad': pad = float(rest.pop(0))
            elif x.endswith('.json'): ranges += [(b['s'], b['e']) for b in json.load(open(x))]
            else: ranges.append(tuple(map(float, x.split('-'))))
        cut(src, dst, ranges, shifts, pad)
    elif cmd == 'insert':
        src, dst, *rest = args
        shifts, gaps = [], []
        while rest:
            x = rest.pop(0)
            if x == '--shift': shifts.append(rest.pop(0))
            else: gaps.append(tuple(map(float, x.split('='))))
        insert(src, dst, gaps, shifts)
    else:
        sys.exit(__doc__)
