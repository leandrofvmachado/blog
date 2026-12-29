#!/usr/bin/env python3
"""Post to Slack under an agent's name. The message is read from stdin (Slack mrkdwn: *bold*, _italic_).

Usage: echo "text" | post.py AGENT CHANNEL [ICON] [IMAGE]
  post.py Thumbnail videos :frame_with_picture: html/thumb-x-1.png
CHANNEL = public channel name or ID. IMAGE = path to a PNG/JPG/GIF, shown under the text.
SLACK_THREAD_TS in the environment = reply in that thread (listen.py sets it).
Token: ~/.config/slack/bot-token (Slack app "My Agents"). Never print it.
"""
import json
import os
import pathlib
import sys
import time
import urllib.parse
import urllib.request

TOKEN = pathlib.Path.home() / ".config/slack/bot-token"


def api(method, fields):
    """Call a Slack method. Slack answers HTTP 200 even on failure: check "ok"."""
    req = urllib.request.Request(
        f"https://slack.com/api/{method}",
        data=urllib.parse.urlencode(fields).encode(),
        headers={"Authorization": f"Bearer {TOKEN.read_text().strip()}"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def must(res):
    if not res["ok"]:
        sys.exit(f"Slack error: {res['error']}")
    return res


def upload(path):
    """Upload without sharing: a direct share would show the app's name, not the agent's."""
    data = path.read_bytes()
    up = must(api("files.getUploadURLExternal", {"filename": path.name, "length": len(data)}))
    req = urllib.request.Request(up["upload_url"], data=data, headers={"Content-Type": "application/octet-stream"})
    urllib.request.urlopen(req, timeout=60).close()
    must(api("files.completeUploadExternal", {"files": json.dumps([{"id": up["file_id"], "title": path.stem}])}))
    return up["file_id"]


def main():
    if not 3 <= len(sys.argv) <= 5:
        sys.exit(__doc__)
    agent, channel, icon, image = (sys.argv[1:] + [None, None])[:4]
    text = sys.stdin.read().strip()
    if not text:
        sys.exit("empty message")
    msg = {"channel": channel, "username": agent, "icon_emoji": icon or ":robot_face:", "text": text}
    if os.environ.get("SLACK_THREAD_TS"):
        msg["thread_ts"] = os.environ["SLACK_THREAD_TS"]
    if image:
        path = pathlib.Path(image)
        if len(text) > 3000:
            sys.exit("text over 3000 characters: too long for a post with an image")
        if not path.is_file():
            sys.exit(f"image not found: {image}")
        msg["blocks"] = json.dumps([
            {"type": "section", "text": {"type": "mrkdwn", "text": text}},
            {"type": "image", "slack_file": {"id": upload(path)}, "alt_text": path.stem},
        ])
    res = api("chat.postMessage", msg)
    for _ in range(5):  # Slack rejects the block until it has processed the new file
        if not image or res.get("error") != "invalid_blocks":
            break
        time.sleep(2)
        res = api("chat.postMessage", msg)
    must(res)
    print(f"posted as {agent}: channel {res['channel']}, ts {res['ts']}")


if __name__ == "__main__":
    main()
