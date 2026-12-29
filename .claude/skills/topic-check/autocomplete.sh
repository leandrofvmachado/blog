#!/usr/bin/env bash
# YouTube Brazil autocomplete for each argument. Usage: autocomplete.sh "query 1" "query 2" ...
set -euo pipefail
for q in "$@"; do
  printf '%s => ' "$q"
  curl -s -G "https://suggestqueries.google.com/complete/search" \
    --data-urlencode "client=firefox" --data-urlencode "ds=yt" \
    --data-urlencode "hl=pt-BR" --data-urlencode "gl=BR" --data-urlencode "q=$q" \
    | iconv -f latin1 -t utf-8 \
    | python3 -c 'import sys,json; print(" | ".join(json.loads(sys.stdin.read())[1][:8]))'
done
