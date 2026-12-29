#!/usr/bin/env bash
# Collect new videos for angle-pulse: list, thumbnail, transcript. No analysis here.
# Usage: collect.sh SOURCES_MD RUN_DIR DAYS SEEN_FILE
# Writes RUN_DIR/videos.tsv (id group lang channel upload_date duration_s views availability title),
# RUN_DIR/thumbs/<id>.jpg and RUN_DIR/transcripts/<id>.txt (via audience-pulse/fetch_transcripts.sh).
# Blog rows (group blog, url = RSS/Atom feed) go to fetch_blogs.py: RUN_DIR/posts.tsv + RUN_DIR/posts/.
# Videos whose id is in SEEN_FILE are skipped (already analyzed on an earlier day).
set -u
SRC="${1:?SOURCES_MD required}"; RUN="${2:?RUN_DIR required}"; DAYS="${3:?DAYS required}"; SEEN="${4:?SEEN_FILE required}"
HERE="$(cd "$(dirname "$0")" && pwd)"
FETCH="$HERE/../audience-pulse/fetch_transcripts.sh"
mkdir -p "$RUN/thumbs"; touch "$SEEN"; rm -f "$RUN/blogs.list"
SINCE=$(date -d "-$DAYS days" +%Y%m%d)
UNTIL="${UNTIL:-99999999}"  # optional env: exclusive upper bound (YYYYMMDD) to skip days already run
PER_CHANNEL=$((5 * DAYS))  # most-viewed videos kept per channel in the window
OUT="$RUN/videos.tsv"; : >"$OUT"
LIST=(yt-dlp --no-update --flat-playlist --extractor-args "youtubetab:approximate_date")
COOKIES=(--cookies-from-browser chrome --js-runtimes node --remote-components ejs:github)
FMT=$'%(id)s\t%(upload_date)s\t%(duration)s\t%(view_count)s\t%(availability)s\t%(channel)s\t%(title)s'

add() { # group lang channel_fallback  < yt-dlp lines
  while IFS=$'\t' read -r id date dur views avail chan title; do
    [ -z "$id" ] && continue
    grep -qxF -e "$id" "$SEEN" && continue  # -e: ids may start with "-"
    cut -f1 "$OUT" | grep -qxF -e "$id" && continue  # same video from two sources
    lang="$2"
    if [ "$lang" = auto ]; then
      lang=$(yt-dlp --no-update "${COOKIES[@]}" --skip-download -O "%(language)s" "https://www.youtube.com/watch?v=$id" 2>/dev/null | cut -c1-2)
      [ "$lang" = pt ] || lang=en  # shortcut: only en/pt tracks are fetched; other languages fall back to en
      sleep $((5 + RANDOM % 10))
    fi
    [ "$chan" = NA ] && chan="$3"
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$id" "$1" "$lang" "$chan" "$date" "$dur" "$views" "$avail" "$title" >>"$OUT"
  done
}

# table rows: | group | name | url | lang | status |
grep -E '^\| *(ai|general|playlist|blog) *\|' "$SRC" | while IFS='|' read -r _ group name url lang status _; do
  read -r group <<<"$group"; read -r url <<<"$url"; read -r lang <<<"$lang"; read -r status <<<"$status"
  name=$(sed 's/^ *//; s/ *$//' <<<"$name")
  [ "$status" = ok ] || { echo "skip: $name ($status)"; continue; }
  if [ "$group" = blog ]; then
    echo "$name=$url" >>"$RUN/blogs.list"; continue
  elif [ "$group" = playlist ]; then
    "${LIST[@]}" "${COOKIES[@]}" --print "$FMT" "$url" 2>"$RUN/list-playlist.log" | add "$group" "$lang" "$name"
  else
    # channel tab is newest first; 30 covers any daily-to-weekly window of these channels.
    # youtube:lang keeps titles in the original language (default is auto-translated to English).
    # Public copy sorts before members-only (NA < subscriber_only), then dedupe by title (early-access
    # reposts), then keep the PER_CHANNEL most viewed: clip channels post ~15 a day.
    "${LIST[@]}" --extractor-args "youtube:lang=$lang" --playlist-end 30 --print "$FMT" "${url%/}/videos" 2>>"$RUN/list.log" \
      | awk -F'\t' -v s="$SINCE" -v u="$UNTIL" '$2 != "NA" && $2 >= s && $2 < u' | sort -t$'\t' -k5,5 | awk -F'\t' '!t[$7]++' \
      | sort -t$'\t' -k4,4nr | head -n "$PER_CHANNEL" | add "$group" "$lang" "$name"
    sleep $((3 + RANDOM % 5))
  fi
  echo "listed: $name"
done

echo "videos: $(wc -l <"$OUT")"
cut -f1 "$OUT" | while read -r id; do
  curl -sf -o "$RUN/thumbs/$id.jpg" "https://i.ytimg.com/vi/$id/maxresdefault.jpg" \
    || curl -sf -o "$RUN/thumbs/$id.jpg" "https://i.ytimg.com/vi/$id/hqdefault.jpg" \
    || echo "$id: no thumbnail"
done
# members-only videos: subtitles are not downloadable, so they are analyzed from title + thumb only
awk -F'\t' '$8 != "subscriber_only" && $8 != "premium_only" {print $1, $3}' "$OUT" | "$FETCH" "$RUN"

if [ -s "$RUN/blogs.list" ]; then
  mapfile -t BLOGS <"$RUN/blogs.list"
  python3 "$HERE/fetch_blogs.py" "$RUN" "$DAYS" "$SEEN" "${BLOGS[@]}"
fi
