#!/usr/bin/env bash
# Voiceover + slide deck -> YouTube MP4.
#   tools/voiceover/make.sh <deck.html> <audio>            sync (if no timeline yet) and render
#   tools/voiceover/make.sh <deck.html> <audio> --sync     redo the sync, overwriting the timeline
#   extra args after the audio go to the renderer, e.g. --start 60 --end 90 for a preview
# Output in tools/voiceover/out/<deck name>/: timeline.json (edit "t" to fix a change), video.mp4
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
deck="$(realpath "$1")"; audio="$(realpath "$2")"; shift 2
resync=0; [[ "${1:-}" == "--sync" ]] && { resync=1; shift; }
out="$here/out/$(basename "$deck" .html)"; mkdir -p "$out"

if [[ $resync == 1 || ! -f "$out/timeline.json" ]]; then
  node "$here/deck.mjs" cues "$deck" "$out/cues.json"
  "$here/.venv/bin/python" "$here/sync.py" "$audio" "$out/cues.json" "$out/timeline.json"
  echo "Check the ~ lines above; edit $out/timeline.json if needed, then run again to render."
  read -rp "Render now? [Y/n] " a; [[ "$a" =~ ^[Nn] ]] && exit 0
fi
node "$here/deck.mjs" render "$deck" "$out/timeline.json" "$audio" "$out/video.mp4" "$@"
