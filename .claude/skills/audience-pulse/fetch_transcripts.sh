#!/usr/bin/env bash
# Download + clean transcripts, one video at a time, with random pauses.
# Usage: fetch_transcripts.sh RUN_DIR < list      (each line: <video_id> <lang>, lang = en | pt)
# Uses the ORIGINAL-language track only (<lang>-orig). The plain `en`/`pt` codes map to the
# auto-translated track, which returns HTTP 429 (yt-dlp issue #13831). Falls back to manual
# subtitles only. Stops on the first 429. Videos with no transcript are listed as SEM TRANSCRICAO.
set -u
RUN="${1:?RUN_DIR required}"
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$RUN/vtt" "$RUN/transcripts"

while read -r id lang; do
  [ -z "${id:-}" ] && continue
  out="$RUN/transcripts/$id.txt"
  if [ -s "$out" ]; then echo "$id: ja existe"; continue; fi
  log="$RUN/vtt/$id.log"

  yt-dlp --write-auto-sub --sub-langs "${lang}-orig" --skip-download --sub-format vtt \
    -o "$RUN/vtt/%(id)s" "https://www.youtube.com/watch?v=$id" >"$log" 2>&1
  f="$RUN/vtt/$id.${lang}-orig.vtt"

  if [ ! -f "$f" ] && ! grep -q "HTTP Error 429" "$log"; then
    # no original auto-caption: try MANUAL subtitles in that language (never the auto-translated track)
    yt-dlp --write-subs --sub-langs "$lang" --skip-download --sub-format vtt \
      -o "$RUN/vtt/%(id)s" "https://www.youtube.com/watch?v=$id" >>"$log" 2>&1
    f="$RUN/vtt/$id.${lang}.vtt"
  fi

  if grep -q "HTTP Error 429" "$log"; then echo "$id: 429, parando (nao insistir)"; exit 2; fi

  if [ -f "$f" ]; then
    python3 "$HERE/clean_vtt.py" "$f" "$out" && fmt -w 220 "$out" >"$out.tmp" && mv "$out.tmp" "$out"
    echo "$id: $(wc -w <"$out") palavras"
  else
    echo "$id: SEM TRANSCRICAO"
  fi
  sleep $((20 + RANDOM % 40))
done
echo FIM
