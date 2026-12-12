#!/usr/bin/env python3
"""Generate a royalty-free lofi hip hop bed (our own synthesis, no samples).

  lofi.py <out.wav> <seconds> [--seed N]

78 BPM, swung hats, soft kick/snare, Rhodes-like 9th chords, sine bass, vinyl crackle.
Needs numpy (tools/voiceover/.venv has it). Output: 48 kHz stereo, peak ~-6 dBFS, quiet on purpose
(it sits under the voice).
"""
import sys, wave
import numpy as np

SR = 48000


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)


def lowpass(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** 4), len(x))


def bandpass(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * ((f > lo) & (f < hi)), len(x))


def hz(m): return 440 * 2 ** ((m - 69) / 12)


def rhodes(m, n, rng):
    t = np.arange(n) / SR
    f = hz(m) * (1 + rng.uniform(-.002, .002))
    s = sum(a * np.sin(2 * np.pi * f * h * t + rng.uniform(0, 6)) * np.exp(-t * h * .9)
            for h, a in [(1, 1), (2, .35), (3, .12), (4, .05)])
    return s * env(n, .012, 1.8) * (1 + .15 * np.sin(2 * np.pi * 4.5 * t))


def main(out, secs, seed=3):
    rng = np.random.default_rng(seed)
    bpm = 78; beat = 60 / bpm; bar = 4 * beat
    n = int((secs + 1) * SR)
    L = np.zeros(n); R = np.zeros(n)
    # Dm9 - G13 - Cmaj9 - Am9 (ii-V-I-vi), voiced around middle C
    chords = [[50, 53, 57, 60, 64], [43, 53, 57, 59, 64], [48, 52, 55, 59, 62], [45, 52, 55, 59, 60]]
    roots = [38, 43, 36, 33]
    kick_n, sn_n, hat_n = int(.35 * SR), int(.25 * SR), int(.05 * SR)
    tk = np.arange(kick_n) / SR
    kick = np.sin(2 * np.pi * (45 * tk + 60 * (1 - np.exp(-tk * 30)) / 30)) * np.exp(-tk * 9)
    nb = 0
    while nb * bar < secs + 1:
        b0 = nb * bar; c = nb % 4
        # chord: slight strum, hits on 1 and the "and" of 3
        for hit, vel in [(0, 1), (2.5 * beat, .55)]:
            for k, m in enumerate(chords[c]):
                i = int((b0 + hit + k * .018) * SR); ln = min(int(bar * SR), n - i)
                if ln <= 0: continue
                s = rhodes(m, ln, rng) * .07 * vel
                L[i:i + ln] += s * (1 - k * .08); R[i:i + ln] += s * (.68 + k * .08)
        # bass
        i = int(b0 * SR); ln = min(int(bar * .95 * SR), n - i)
        if ln > 0:
            tb = np.arange(ln) / SR
            s = np.sin(2 * np.pi * hz(roots[c]) * tb) * env(ln, .02, 1.4) * .22
            L[i:i + ln] += s; R[i:i + ln] += s
        # drums: kick 1, 2.5(+swing ghost), snare 2 and 4, swung 8th hats
        for pos, v in [(0, 1), (1.75, .5), (2.5, .8)]:
            i = int((b0 + pos * beat) * SR); ln = min(kick_n, n - i)
            if ln > 0: L[i:i + ln] += kick[:ln] * .5 * v; R[i:i + ln] += kick[:ln] * .5 * v
        for pos in (1, 3):
            i = int((b0 + pos * beat + .012) * SR); ln = min(sn_n, n - i)
            if ln <= 0: continue
            s = bandpass(rng.standard_normal(sn_n), 900, 5000)[:ln] * np.exp(-np.arange(ln) / SR * 22) * .18
            s += np.sin(2 * np.pi * 185 * np.arange(ln) / SR) * np.exp(-np.arange(ln) / SR * 30) * .12
            L[i:i + ln] += s; R[i:i + ln] += s
        for e in range(8):
            sw = .33 * beat * .5 if e % 2 else 0  # swing the off-beats
            i = int((b0 + e * beat / 2 + sw) * SR); ln = min(hat_n, n - i)
            if ln <= 0: continue
            s = bandpass(rng.standard_normal(hat_n), 6000, 14000)[:ln] * np.exp(-np.arange(ln) / SR * 80)
            v = (.05 if e % 2 else .08) * rng.uniform(.7, 1)
            L[i:i + ln] += s * v * .8; R[i:i + ln] += s * v
        nb += 1
    # vinyl: low hiss + sparse crackle
    hiss = lowpass(rng.standard_normal(n), 3000) * .006
    crackle = (rng.random(n) > .9996) * rng.uniform(-.25, .25, n)
    L += hiss + crackle; R += hiss + np.roll(crackle, 37)
    # tape-ish: soft lowpass and saturation
    L, R = np.tanh(lowpass(L, 4200) * 1.4), np.tanh(lowpass(R, 4200) * 1.4)
    fade = np.ones(n); fo = int(1.5 * SR); fade[-fo:] = np.linspace(1, 0, fo); fade[:int(.3 * SR)] = np.linspace(0, 1, int(.3 * SR))
    st = np.stack([L * fade, R * fade], 1)
    st *= .5 / np.max(np.abs(st))
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype('<i2').tobytes())


if __name__ == '__main__':
    a = sys.argv[1:]
    seed = int(a[a.index('--seed') + 1]) if '--seed' in a else 3
    main(a[0], float(a[1]), seed)
