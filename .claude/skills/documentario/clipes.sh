#!/bin/bash
# Trechos de vídeos CC BY do YouTube, já no tamanho da moldura (1500x844, sem som).
#   clipes.sh <pasta de mídia> <lista.txt>     linha: nome id início duração [filtro ffmpeg]   (# = comentário)
# Confere a licença de cada vídeo antes de baixar. Trecho que já existe não é refeito.
export M=$1 T=$(mktemp -d)
one(){ set -- $1; local n=$1 id=$2 s=$3 d=$4 f=${5:-null} i; [ -s "$M/$n.mp4" ] && exit 0
 yt-dlp --no-update --skip-download --print license "https://www.youtube.com/watch?v=$id" 2>/dev/null | grep -q 'Creative Commons' || { echo "$n SEM LICENÇA CC (ou vídeo inacessível)"; exit 0; }
 timeout 100 yt-dlp --no-update -q -f "bv*[height<=1080][vcodec^=avc1]/bv*[height<=1080]" --download-sections "*$s-$((s+d+1))" --force-keyframes-at-cuts -o "$T/$n.%(ext)s" "https://www.youtube.com/watch?v=$id" 2>&1 | grep -v WARN | tail -1
 i=$(/bin/ls "$T/$n".* 2>/dev/null | head -1); [ -z "$i" ] && { echo "$n FALHOU"; exit 0; }
 ffmpeg -nostdin -y -v error -i "$i" -t "$d" -an -vf "$f,scale=1500:844:force_original_aspect_ratio=increase,crop=1500:844,fps=30" -c:v libx264 -crf 20 -g 15 -pix_fmt yuv420p "$M/$n.mp4" && echo "$n ok"; }
export -f one
grep -Ev '^(#|$)' "$2" | xargs -P 4 -d '\n' -I{} bash -c 'one "$1"' _ {}
