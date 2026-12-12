#!/usr/bin/env bash
# Render each variant (#1..#N) of a thumbnail HTML to PNG, plus a small-size preview sheet.
# Usage: render.sh html/thumb-<slug>.html [N=1]
set -euo pipefail
html=$(realpath "$1"); n=${2:-1}
dir=$(dirname "$html"); base=$(basename "$html" .html)
for i in $(seq 1 "$n"); do
  out="$dir/$base-$i.png"
  chromium --headless=new --hide-scrollbars --window-size=1280,720 --virtual-time-budget=2000 \
    --screenshot="$out" "file://$html#$i" 2>/dev/null
  echo "$out"
done
# Preview at YouTube feed size (~320x180): text that is unreadable here is too small.
montage "$dir/$base"-[0-9]*.png -resize 320x180 -tile x1 -geometry +8+8 -background '#222' "$dir/$base-small.png"
echo "$dir/$base-small.png"
