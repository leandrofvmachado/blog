"""Build a music bed for the whole video from a few tracks, one per part.

  .venv/bin/python bed.py <out.wav> <duration_s> <track.mp3>@<start_s> [<track.mp3>@<start_s> ...]

Each track loops (3 s crossfade at the seam) from its start until the next part starts; parts
crossfade over 3 s. Fades in at 0 and out over the last 4 s. Level is set to -28 LUFS, about
14 dB under a -14 LUFS voice; sfx.sh ducks it further while the voice talks.
"""
import json, subprocess, sys, wave
import numpy as np

SR, XF, LUFS = 48000, 3.0, -28.0


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def looped(a, n):
    """a repeated to n samples, each seam crossfaded over XF seconds."""
    x = int(XF * SR)
    out = a.copy()
    while len(out) < n:
        r = np.linspace(0, 1, x)[:, None]
        out = np.concatenate([out[:-x], out[-x:] * (1 - r) + a[:x] * r, a[x:]])
    return out[:n]


def lufs(path):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(json.loads(o[o.rindex('{'):])['input_i'])


def main(out, dur, parts):
    n, x = int(dur * SR), int(XF * SR)
    parts = sorted((float(s), p) for p, s in (q.rsplit('@', 1) for q in parts))
    bed = np.zeros((n, 2))
    for k, (s, path) in enumerate(parts):
        a, b = int(s * SR), (int(parts[k + 1][0] * SR) if k + 1 < len(parts) else n)
        seg = looped(load(path), min(n, b + x) - a)
        env = np.ones(len(seg))
        if k: env[:x] = np.linspace(0, 1, x)                      # crossfade in from the previous part
        if k + 1 < len(parts): env[-x:] = np.linspace(1, 0, x)    # and out into the next
        bed[a:a + len(seg)] += seg * env[:, None]
    bed[:int(1.5 * SR)] *= np.linspace(0, 1, int(1.5 * SR))[:, None]
    bed[-4 * SR:] *= np.linspace(1, 0, 4 * SR)[:, None]
    tmp = out + '.tmp.wav'
    write(tmp, bed)
    write(out, bed * 10 ** ((LUFS - lufs(tmp)) / 20))
    subprocess.run(['rm', '-f', tmp])


def write(path, a):
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(a, -1, 1) * 32767).astype('<i2').tobytes())


if __name__ == '__main__':
    if len(sys.argv) < 4: sys.exit(__doc__)
    main(sys.argv[1], float(sys.argv[2]), sys.argv[3:])
