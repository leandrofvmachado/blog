#!/usr/bin/env python3
"""Turn a YouTube .vtt (auto-captions roll each line several times) into plain text.

Usage: clean_vtt.py in.vtt [out.txt]   (prints to stdout when out.txt is omitted)
"""
import re
import sys


def clean(vtt: str) -> str:
    out, prev = [], ""
    for line in vtt.splitlines():
        line = line.strip()
        if not line or line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")) or "-->" in line:
            continue
        line = re.sub(r"<[^>]+>", "", line).strip()  # <c>, <00:00:01.000>
        if line and line != prev:
            out.append(line)
            prev = line
    # auto-captions repeat the previous line as the first half of the next one
    merged = []
    for line in out:
        if merged and line.startswith(merged[-1]):
            merged[-1] = line
        elif merged and merged[-1].endswith(line):
            continue
        else:
            merged.append(line)
    return " ".join(merged)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    text = clean(open(sys.argv[1], encoding="utf-8").read())
    if len(sys.argv) > 2:
        open(sys.argv[2], "w", encoding="utf-8").write(text + "\n")
    else:
        print(text)
