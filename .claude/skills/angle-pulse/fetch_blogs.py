#!/usr/bin/env python3
"""Collect new blog posts for angle-pulse from RSS/Atom feeds.

Usage: fetch_blogs.py RUN_DIR DAYS SEEN_FILE NAME=FEED_URL [NAME=FEED_URL ...]
Writes RUN_DIR/posts.tsv (id, blog, date, url, title) and RUN_DIR/posts/<id>.txt (post text).
Posts whose id is in SEEN_FILE are skipped. When the feed carries only a summary, the post page
is fetched and the text of its <article> (or whole body) is kept.
"""
import datetime as dt
import email.utils
import hashlib
import html.parser
import pathlib
import random
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET

ATOM = "{http://www.w3.org/2005/Atom}"
CONTENT = "{http://purl.org/rss/1.0/modules/content/}encoded"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) angle-pulse"}


class Text(html.parser.HTMLParser):
    SKIP = {"script", "style", "nav", "header", "footer", "aside", "form"}

    def __init__(self, only_article):
        super().__init__()
        self.only_article, self.in_article, self.skip, self.parts = only_article, 0, 0, []

    def handle_starttag(self, tag, _):
        if tag == "article":
            self.in_article += 1
        if tag in self.SKIP:
            self.skip += 1
        if tag in ("p", "br", "div", "li", "h1", "h2", "h3", "h4"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag == "article":
            self.in_article -= 1
        if tag in self.SKIP and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip and (self.in_article or not self.only_article):
            self.parts.append(data)


def to_text(markup):
    for only_article in (True, False):
        p = Text(only_article)
        p.feed(markup)
        text = "\n".join(l.strip() for l in "".join(p.parts).splitlines() if l.strip())
        if len(text) > 500 or not only_article:
            return text


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def entries(feed_xml):
    root = ET.fromstring(feed_xml)
    for i in root.iter("item"):  # RSS
        yield (email.utils.parsedate_to_datetime(i.findtext("pubDate")), i.findtext("link"),
               i.findtext("title"), i.findtext(CONTENT) or i.findtext("description") or "")
    for e in root.iter(ATOM + "entry"):  # Atom
        link = next((l.get("href") for l in e.iter(ATOM + "link") if l.get("rel", "alternate") == "alternate"), "")
        date = e.findtext(ATOM + "published") or e.findtext(ATOM + "updated")
        yield (dt.datetime.fromisoformat(date.replace("Z", "+00:00")), link,
               e.findtext(ATOM + "title"), e.findtext(ATOM + "content") or "")


def main():
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    run, days, seen_file = pathlib.Path(sys.argv[1]), int(sys.argv[2]), pathlib.Path(sys.argv[3])
    seen = set(seen_file.read_text().split()) if seen_file.exists() else set()
    since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)
    (run / "posts").mkdir(parents=True, exist_ok=True)
    with open(run / "posts.tsv", "w", encoding="utf-8") as out:
        for arg in sys.argv[4:]:
            name, feed = arg.split("=", 1)
            try:
                items = list(entries(get(feed)))
            except Exception as e:  # one broken feed must not stop the others
                print(f"{name}: feed error {e}")
                continue
            new = 0
            for date, url, title, body in items:
                pid = "blog-" + hashlib.sha1(url.encode()).hexdigest()[:10]
                if date < since or pid in seen:
                    continue
                text = to_text(body)
                if len(text) < 2000:  # feed has only a summary: read the page
                    time.sleep(random.uniform(2, 6))
                    try:
                        text = to_text(get(url))
                    except Exception as e:
                        print(f"{url}: page error {e}, keeping feed summary")
                (run / "posts" / f"{pid}.txt").write_text(text + "\n", encoding="utf-8")
                clean_title = " ".join(title.split())
                out.write(f"{pid}\t{name}\t{date.date().isoformat()}\t{url}\t{clean_title}\n")
                new += 1
            print(f"listed: {name} ({new} new)")


if __name__ == "__main__":
    main()
