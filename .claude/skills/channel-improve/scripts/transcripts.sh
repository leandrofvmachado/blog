#!/usr/bin/env bash
# Fetch auto-captions (original track; en/pt tracks return 429) + thumbnails for YouTube ids,
# then write <id>.txt with [mm:ss] marks every ~15s and print filler counts per minute.
# usage: transcripts.sh <out_dir> <id>...
set -euo pipefail
out=$1; shift
mkdir -p "$out"
for id in "$@"; do
  ~/.local/bin/yt-dlp -q --no-warnings --skip-download --write-auto-subs --sub-langs '.*-orig' \
    --sub-format vtt --write-thumbnail --convert-thumbnails jpg -o "$out/%(id)s.%(ext)s" "https://youtu.be/$id" || echo "failed: $id" >&2
done
python3 -I "$(dirname "$0")/vtt2txt.py" "$out"/*.vtt
