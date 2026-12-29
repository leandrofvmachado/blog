#!/bin/bash
# folha.sh arquivo saída.jpg n colunas [início] [duração]
f=$1; o=$2; n=$3; c=$4; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); d=${d%.*}; s=${5:-0}; L=${6:-$((d-s))}
I=(); for ((i=0;i<n;i++)); do t=$((s+i*L/n)); I+=("$t"); done
T=$(mktemp -d); for t in "${I[@]}"; do ffmpeg -nostdin -y -v error -ss $t -i "$f" -frames:v 1 -vf "scale=300:169:force_original_aspect_ratio=decrease,pad=300:169:-1:-1,drawtext=text='$t s':fontsize=22:fontcolor=yellow:box=1:boxcolor=black" $T/$(printf %05d $t).png; done
ffmpeg -nostdin -y -v error -pattern_type glob -i "$T/*.png" -vf "tile=${c}x$(( (n+c-1)/c ))" -frames:v 1 "$o"
