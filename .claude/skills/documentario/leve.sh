#!/bin/bash
# Versão 720p de até 31 MB para o artefato (limite: 32 MB por arquivo).   leve.sh <filme.mp4> <saida.mp4>
set -euo pipefail
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); t=$(mktemp -d)
v=$(awk -v d="$d" 'BEGIN{b=30.5*8*1024*1024/d/1000-68; print int(b>1400?1400:b)}')
o=(-vf scale=1280:-2,fps=30 -c:v libx264 -preset medium -b:v "${v}k" -maxrate "$((v*4))k" -bufsize "$((v*8))k" -g 150 -pix_fmt yuv420p -passlogfile "$t/p")
ffmpeg -nostdin -y -v error -i "$1" "${o[@]}" -pass 1 -an -f null /dev/null
ffmpeg -nostdin -y -v error -i "$1" "${o[@]}" -pass 2 -c:a aac -b:a 64k -ac 2 -movflags +faststart "$2"
[ "$(stat -c %s "$2")" -le 33000000 ] || { echo "GRANDE DEMAIS"; exit 1; }; echo "leve ok ${v}k $(du -h "$2" | cut -f1)"
