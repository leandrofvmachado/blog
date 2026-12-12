#!/usr/bin/env bash
# Mix a soft whoosh (synthesized pink noise, -12 dB) 0.3s before each slide change.
#   tools/voiceover/sfx.sh <voice.wav> <timeline.json> <final.wav>
set -euo pipefail
voice="$1"; tl="$2"; out="$3"; dir="$(dirname "$out")"
whoosh="$dir/whoosh.wav"
[[ -f "$whoosh" ]] || ffmpeg -y -loglevel error -f lavfi -i "anoisesrc=color=pink:duration=0.7:sample_rate=48000:seed=7" \
  -af "highpass=f=400,lowpass=f=2500,afade=t=in:d=0.3:curve=qsin,afade=t=out:st=0.3:d=0.4:curve=qsin,volume=-6dB,aformat=channel_layouts=mono" "$whoosh"
python3 - "$tl" > "$dir/mix.txt" <<'EOF'
import json, sys
ts = [e['t'] for e in json.load(open(sys.argv[1])) if e['step'] == 0 and e['slide'] > 1]
p = [f"[1:a]asplit={len(ts)}" + ''.join(f"[s{i}]" for i in range(len(ts)))]
p += [f"[s{i}]adelay={int(max(0, t - 0.3) * 1000)}:all=1,volume=-12dB[w{i}]" for i, t in enumerate(ts)]
p.append("[0:a]apad=pad_dur=6[v]")
# level=disabled: alimiter's auto-gain would otherwise lift the whole track
p.append("[v]" + ''.join(f"[w{i}]" for i in range(len(ts))) + f"amix=inputs={len(ts) + 1}:normalize=0:duration=first,alimiter=limit=0.89:level=disabled[out]")
print(';'.join(p))
EOF
ffmpeg -y -loglevel error -i "$voice" -i "$whoosh" -filter_complex_script "$dir/mix.txt" -map "[out]" -ar 48000 -c:a pcm_s16le "$out"
ffmpeg -hide_banner -i "$out" -af ebur128=framelog=quiet:peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"
