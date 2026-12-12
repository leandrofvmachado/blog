#!/usr/bin/env python3
"""Build vertical Shorts from a finished long video (the /video + /video-assemble outputs).

  reel.py <spec.json> [clip numbers...]      (run from the repo root)

spec.json:
{
  "deck": "html/<Title>.html",
  "dir": "tools/voiceover/out/<Title>",     # has final.wav, timeline.json, timeline.words.json
  "slug": "prompt-ruim",
  "words": "words.final.json",               # optional: word timings file in dir; default timeline.words.json
  "voice": "voice_br.wav",                  # optional: the voice without whooshes; default = auto
  "speed": 1.1,                             # optional voice speed-up (pitch kept)
  "music": "path/to/track.wav",             # optional; default = generated lofi (lofi.py)
  "fixes": {"lit": "lead"},                 # caption word fixes (Whisper mistakes)
  "clips": [{"hook": "Por que a IA te dá <b>resultado medíocre</b>?", "tag": "PROMPT",
             "segments": [[12.4, 57.0]], "cta": "vídeo completo no canal",
             "fixes": {"sem": "100k", "cá": ""}}]   # optional per-clip fixes; "" drops the word
}

Per clip n: html/reel-<slug>-<n>.html, <dir>/reel-<n>.wav (voice + sfx + music, -14 LUFS),
<dir>/reel-<n>.timeline.json, and the render command.
"""
import json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
PY = 'tools/voiceover/.venv/bin/python'
CTA_SEC = 2.5      # last seconds show the CTA pill
KEEP = 0.06        # silence kept at each side of a cut pause (so a pause becomes ~0.12s)
GAP = 3.0          # never more than this without something happening on screen
BEAT = 2.4         # spacing of the extra camera beats that fill a gap
SFX_DB = {'whoosh': -14, 'pop': -20, 'swish': -24, 'impact': -12, 'dim': -16}
SLIDE_FX = ['push', 'rise', 'pull']                 # slide-change transitions, in rotation
BEAT_FX = ['zoomin', 'spot', 'zoomout']             # one effect per beat, in rotation ('outline' only by hand)
FX_SFX = {'zoomin': 'swish', 'zoomout': 'swish', 'spot': 'dim', 'outline': 'pop'}
MUSIC_DB = -8      # music level before ducking (track is -20 LUFS); ducked further under the voice


def run(*a): return subprocess.run(a, check=True, capture_output=True, text=True)


def dur(f): return float(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)).stdout)


def pick_voice(D, spec):
    if spec.get('voice'): return D / spec['voice']
    # sfx.sh pads final.wav by 6s: the voice it was made from is 6s shorter
    fl = dur(D / 'final.wav')
    for f in sorted(D.glob('voice*.wav')):
        if abs(dur(f) + 6 - fl) < 0.05: return f
    return D / 'final.wav'


def pieces_of(voice, s, e):
    """Split [s, e] at its pauses: each pause > 2*KEEP keeps only KEEP on each side."""
    err = subprocess.run(['ffmpeg', '-hide_banner', '-ss', str(s), '-t', str(e - s), '-i', str(voice),
                          '-af', 'silencedetect=n=-32dB:d=0.18', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]
    out, cur = [], s
    for a, b in zip(st, en):
        a, b = s + a, s + b
        if b - a > 2 * KEEP + 0.02 and a > cur:
            out.append((cur, a + KEEP)); cur = b - KEEP
    out.append((cur, e))
    return [p for p in out if p[1] - p[0] > 0.02]


def chunks(words, max_words=3, max_chars=16):
    out, cur = [], []
    for k, w in enumerate(words):
        cur.append(w)
        nxt = words[k + 1]['t'] if k + 1 < len(words) else 1e9
        text = ' '.join(x['w'] for x in cur)
        if (len(cur) >= max_words or len(text) >= max_chars or re.search(r'[.,?!:;]$', w['raw'])
                or nxt - w['t'] > 0.6):
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def clean(word, fixes):
    core = re.sub(r'^[^\wÀ-ÿ]+|[^\wÀ-ÿ%$]+$', '', word.strip())
    return fixes.get(core.lower(), core)


def make_sfx(D):
    """Synthesize the sound effects once per video folder."""
    lav = {
        'whoosh': ('anoisesrc=color=pink:duration=0.6:sample_rate=48000:seed=7',
                   'highpass=f=300,lowpass=f=3000,afade=t=in:d=0.35:curve=qsin,afade=t=out:st=0.35:d=0.25'),
        'pop': ("aevalsrc='0.8*sin(2*PI*(500+700*exp(-t*45))*t)*exp(-t*28)':d=0.18:s=48000", 'lowpass=f=4000'),
        'swish': ('anoisesrc=color=white:duration=0.3:sample_rate=48000:seed=11',
                  'highpass=f=2500,lowpass=f=9000,afade=t=in:d=0.15:curve=qsin,afade=t=out:st=0.15:d=0.15'),
        'dim': ('anoisesrc=color=brown:duration=0.5:sample_rate=48000:seed=5',
                'lowpass=f=700,afade=t=in:d=0.08,afade=t=out:st=0.1:d=0.4'),
        'impact': ("aevalsrc='0.9*sin(2*PI*(42+80*exp(-t*18))*t)*exp(-t*5)':d=0.8:s=48000", 'lowpass=f=600'),
    }
    out = {}
    for k, (src, af) in lav.items():
        f = D / f'sfx_{k}.wav'
        if not f.exists():
            run('ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', src, '-af', af + ',aformat=channel_layouts=mono', str(f))
        out[k] = f
    return out


def build(spec, only):
    deck, D, slug = Path(spec['deck']), Path(spec['dir']), spec['slug']
    speed = spec.get('speed', 1.1)
    timeline = json.loads((D / 'timeline.json').read_text())
    words = json.loads((D / spec.get('words', 'timeline.words.json')).read_text())
    fixes = {k.lower(): v for k, v in spec.get('fixes', {}).items()}
    voice = pick_voice(D, spec)
    sfx = make_sfx(D)
    html = deck.read_text()
    overlay = (HERE / 'overlay.html').read_text()
    for n, clip in enumerate(spec['clips'], 1):
        if only and n not in only: continue
        cf = {**fixes, **{k.lower(): v for k, v in clip.get('fixes', {}).items()}}   # per-clip fixes win
        # 1. pieces of source audio, and the source -> clip time map
        pieces, off = [], 0.0   # (src_s, src_e, clip_t0)
        for s, e in clip['segments']:
            for a, b in pieces_of(voice, s, e):
                pieces.append((a, b, off)); off += (b - a) / speed
        total = off

        def cmap(t, seg):
            s, e = seg
            for a, b, t0 in pieces:
                if a < s - 1e-6 or b > e + 1e-6: continue
                if t < a: return t0          # inside a removed pause: snap to the next piece
                if t < b: return t0 + (t - a) / speed
            return None

        # 2. states (slide/step) and caption words on the clip clock
        states, ws = [], []
        for seg in clip['segments']:
            s, e = seg
            before = [x for x in timeline if x['t'] <= s]
            first = before[-1] if before else timeline[0]
            states.append({'t': round(cmap(s, seg), 3), 'slide': first['slide'], 'step': first['step']})
            states += [{'t': round(cmap(x['t'], seg), 3), 'slide': x['slide'], 'step': x['step']}
                       for x in timeline if s < x['t'] < e]
            for w in words:
                if s <= w['start'] < e:
                    c = clean(w['w'], cf)
                    if c: ws.append({'w': c, 'raw': w['w'].strip(), 't': round(cmap(w['start'], seg), 3)})
        # the first frame is the Shorts thumbnail: never open on a slide with nothing revealed yet
        if states[0]['step'] == 0 and any(x['slide'] == states[0]['slide'] and x['step'] == 1 for x in timeline):
            states[0]['step'] = 1
            if len(states) > 1 and states[1]['slide'] == states[0]['slide'] and states[1]['step'] == 1: states.pop(1)
        assert all(a['t'] <= b['t'] for a, b in zip(states, states[1:])), 'states not increasing'

        # 3. beats: fill every stretch longer than GAP with camera beats (zoom to another element)
        beats, marks = [], [x['t'] for x in states] + [total]
        for a, b in zip(marks, marks[1:]):
            if b - a <= GAP: continue
            k, t = 0, a + BEAT
            while t < b - 0.8:
                beats.append({'t': round(t, 3), 'k': k, 'fx': BEAT_FX[len(beats) % len(BEAT_FX)]}); k += 1; t += BEAT
        n_slide = 0
        for p, x in zip(states, states[1:]):
            if x['slide'] != p['slide']: x['fx'] = SLIDE_FX[n_slide % len(SLIDE_FX)]; n_slide += 1

        # 4. sound effects on every move
        hits = [('impact', 0.0)]
        for p, x in zip(states, states[1:]):
            if x['t'] < 0.05: continue
            hits.append(('whoosh', max(0, x['t'] - 0.3)) if x['slide'] != p['slide'] else ('pop', x['t']))
        hits += [(FX_SFX[b['fx']], max(0, b['t'] - 0.1)) for b in beats]

        reel = {'hook': clip['hook'], 'tag': clip.get('tag', ''), 'cta': clip.get('cta', 'vídeo completo no canal'),
                'dur': round(total, 3), 'ctaSec': CTA_SEC, 'states': states, 'beats': beats,
                'chunks': [[{'w': w['w'], 't': w['t']} for w in ch] for ch in chunks(ws)]}
        page = html.replace('</body>', f'<script>const REEL={json.dumps(reel, ensure_ascii=False)};</script>\n{overlay}\n</body>', 1)
        out_html = deck.parent / f'reel-{slug}-{n}.html'
        out_html.write_text(page)

        # 5. audio: voice pieces (5 ms fades at each cut) -> speed -> + sfx + ducked music -> -14 LUFS
        music = Path(spec['music']) if spec.get('music') else D / f'lofi-{n}.wav'
        if not spec.get('music'):
            run(PY, str(HERE / 'lofi.py'), str(music), str(total + 1), '--seed', str(n))
        wav, tl = D / f'reel-{n}.wav', D / f'reel-{n}.timeline.json'
        args, f = ['-i', str(voice)], []
        for k, (a, b, _) in enumerate(pieces):
            f.append(f'[0:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.005,'
                     f'afade=t=out:st={b - a - 0.005:.4f}:d=0.005[p{k}]')
        f.append(''.join(f'[p{k}]' for k in range(len(pieces))) + f'concat=n={len(pieces)}:v=0:a=1,'
                 f'atempo={speed},aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][key]')
        names = list(sfx)
        for k in names: args += ['-i', str(sfx[k])]
        args += ['-i', str(music)]
        mi = len(names) + 1
        mix = []
        for j, (k, t) in enumerate(hits):
            f.append(f'[{names.index(k) + 1}:a]adelay={int(t * 1000)}:all=1,volume={SFX_DB[k]}dB,'
                     f'aformat=sample_rates=48000:channel_layouts=stereo[h{j}]')
            mix.append(f'[h{j}]')
        f.append(f'[{mi}:a]atrim=0:{total + 0.6:.3f},volume={MUSIC_DB}dB,aformat=sample_rates=48000:channel_layouts=stereo[m0]')
        f.append('[m0][key]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=400[m]')
        f.append(f'[v][m]{"".join(mix)}amix=inputs={len(mix) + 2}:normalize=0:duration=first,'
                 f'apad=pad_dur=0.6,atrim=0:{total + 0.5:.3f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]')
        script = D / f'reel-{n}.mix.txt'
        script.write_text(';'.join(f))
        run('ffmpeg', '-y', '-loglevel', 'error', *args, '-filter_complex_script', str(script), '-map', '[out]',
            '-c:a', 'pcm_s16le', str(wav))
        tl.write_text(json.dumps([{'slide': 1, 'step': 0, 't': 0}]))
        cut = sum(e - s for s, e in clip['segments']) - sum(b - a for a, b, _ in pieces)
        print(f'reel {n}: {total:.1f}s (pauses cut {cut:.1f}s, speed {speed}x), {len(states)} states, '
              f'{len(beats)} beats, {len(hits)} sfx, {len(reel["chunks"])} caption chunks -> {out_html}')
        print(f'  render: (cd tools/voiceover && node deck.mjs render "../../{out_html}" "../../{tl}" "../../{wav}" '
              f'"../../{D}/reel-{n}.mp4" --size 1080x1920 --end {total + 0.5:.2f})')
        if not 30 <= total <= 60: print(f'  NOTE: {total:.0f}s is outside the 30-60s target')


if __name__ == '__main__':
    build(json.loads(Path(sys.argv[1]).read_text()), {int(x) for x in sys.argv[2:]})
