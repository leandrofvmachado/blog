#!/usr/bin/env bash
# Mix a soft whoosh (synthesized pink noise, -12 dB) 0.3s before each slide change.
# Also step sounds from the deck (data-sfx) and, optionally, a music bed (bed.py) ducked under the voice.
#   tools/voiceover/sfx.sh <voice.wav> <timeline.json> <final.wav> [bed.wav]
set -euo pipefail
voice="$1"; tl="$2"; out="$3"; bed="${4:-}"; dir="$(dirname "$out")"
whoosh="$dir/whoosh.wav"
[[ -f "$whoosh" ]] || ffmpeg -y -loglevel error -f lavfi -i "anoisesrc=color=pink:duration=0.7:sample_rate=48000:seed=7" \
  -af "highpass=f=400,lowpass=f=2500,afade=t=in:d=0.3:curve=qsin,afade=t=out:st=0.3:d=0.4:curve=qsin,volume=-6dB,aformat=channel_layouts=mono" "$whoosh"
python3 - "$tl" "$bed" > "$dir/mix.txt" <<'EOF'
import json, sys
ts = [e['t'] for e in json.load(open(sys.argv[1])) if e['step'] == 0 and e['slide'] > 1]
p = [f"[1:a]asplit={len(ts)}" + ''.join(f"[s{i}]" for i in range(len(ts)))]
p += [f"[s{i}]adelay={int(max(0, t - 0.3) * 1000)}:all=1,volume=-12dB[w{i}]" for i, t in enumerate(ts)]
# steps with an sfx (data-sfx="kind[:arg][@delay]" in the deck): typing clicks, soft pop, tick, fill swell, drop thump
SND = {
    'pop':  ("sin(2*PI*(700-300*t/0.09)*t)*exp(-t*35)", 0.12, "volume=-22dB"),
    'tick': ("(random(0)*2-1)*exp(-t*600)", 0.03, "highpass=f=2000,volume=-20dB"),
    'fill': ("(random(0)*2-1)*pow(t/1.5\\,2)", 1.5, "highpass=f=300,lowpass=f=3000,afade=t=out:st=1.4:d=0.1,volume=-24dB"),
    'drop': ("sin(2*PI*(140-60*t/0.2)*t)*exp(-t*18)", 0.25, "volume=-18dB"),
}
fx = []
for e, one in ((e, one) for e in json.load(open(sys.argv[1])) for one in e.get('sfx', '').split(',') if one):
    kind, _, delay = one.partition('@')
    kind, _, arg = kind.partition(':')
    t = e['t'] + float(delay or 0)
    if kind == 'type':  # one key click per char, 55 ms apart, from 0.3 s after the step
        n = int(arg); fx.append((t + 0.3, f"aevalsrc=exprs='(random(0)*2-1)*exp(-mod(t\\,0.055)*400)':s=48000:d={n * 0.055:.3f},highpass=f=1200,lowpass=f=6000,volume=-14dB"))
    else:
        ex, d, chain = SND[kind]; fx.append((t, f"aevalsrc=exprs='{ex}':s=48000:d={d},{chain}"))
p += [f"{src},adelay={int(t * 1000)}:all=1[k{i}]" for i, (t, src) in enumerate(fx)]
bed = sys.argv[2]
if bed:  # music: mono, ducked ~6 dB while the voice talks
    p.append("[0:a]apad=pad_dur=6,asplit=2[v][sc]")
    p.append("[2:a]aformat=channel_layouts=mono[bm];[bm][sc]sidechaincompress=threshold=0.03:ratio=2.5:attack=60:release=900[bg]")
else:
    p.append("[0:a]apad=pad_dur=6[v]")
# level=disabled: alimiter's auto-gain would otherwise lift the whole track
p.append("[v]" + ''.join(f"[w{i}]" for i in range(len(ts))) + ''.join(f"[k{i}]" for i in range(len(fx))) + ('[bg]' if bed else '')
         + f"amix=inputs={len(ts) + len(fx) + 1 + bool(bed)}:normalize=0:duration=first,alimiter=limit=0.89:level=disabled[out]")
print(';'.join(p))
EOF
ffmpeg -y -loglevel error -i "$voice" -i "$whoosh" ${bed:+-i "$bed"} -filter_complex_script "$dir/mix.txt" -map "[out]" -ar 48000 -c:a pcm_s16le "$out"
ffmpeg -hide_banner -i "$out" -af ebur128=framelog=quiet:peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"
