#!/usr/bin/env bash
# Clean a raw voiceover for YouTube: trim lead silence to 0.3s, shorten pauses, highpass, denoise, EQ, compress,
# then two-pass loudnorm to -14 LUFS / -1.5 dBTP. Output: 48 kHz mono-or-stereo 16-bit WAV.
#   tools/voiceover/clean.sh [--strong] <raw audio> <voice.wav>
# --strong: RNNoise speech denoise (models/std.rnnn), declick and de-esser on top of the normal chain.
set -euo pipefail
STRONG=0; [ "${1:-}" = --strong ] && { STRONG=1; shift; }
in="$1"; out="$2"; pre="${out%.wav}.pre.wav"
CH="silenceremove=start_periods=1:start_threshold=-32dB:start_silence=0.3:stop_periods=-1:stop_duration=0.6:stop_silence=0.35:stop_threshold=-32dB,highpass=f=80,afftdn=nf=-40:nr=10,equalizer=f=250:t=q:w=1.2:g=-2.5,equalizer=f=3500:t=q:w=1.5:g=2.5,equalizer=f=9000:t=h:w=2000:g=1.5,acompressor=threshold=-22dB:ratio=3:attack=10:release=150:makeup=3,alimiter=limit=0.35:level=false:attack=5:release=50"
[ $STRONG = 1 ] && CH="${CH/afftdn=nf=-40:nr=10/arnndn=m=$(dirname "$0")/models/std.rnnn:mix=0.85,adeclick,afftdn=nf=-45:nr=6}" && CH="${CH/acompressor/deesser=i=0.4:f=0.5,acompressor}"
ffmpeg -y -loglevel error -i "$in" -af "$CH" -ar 48000 -c:a pcm_s16le "$pre"
J=$(ffmpeg -hide_banner -i "$pre" -af loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -loglevel error -i "$pre" -af "loudnorm=I=-14:TP=-1.5:LRA=7:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 -c:a pcm_s16le "$out"
rm -f "$pre"
printf 'before: %ss  after: %ss\n' "$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")" "$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")"
ffmpeg -hide_banner -i "$out" -af ebur128=framelog=quiet:peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"
