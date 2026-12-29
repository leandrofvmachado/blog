#!/usr/bin/env python3
"""What separates the videos that worked on one radar problem, tagged blind: explosive against good + weak, and explosive + good against weak.

compare.py all "<part of the problem's name>" DIR    every video. Numbered sheets + titles, without saying which is which
compare.py pick "<part of the problem's name>" DIR   small version: explosive against weak, matched by channel
compare.py count DIR                                 DIR/tags.json {"1": {"tag": true, ...}, ...} against the answer key, in both comparisons
compare.py --test
"""
import html, json, random, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from math import comb
from pathlib import Path

RADAR = Path(__file__).resolve().parents[4] / "tools/radar"
SIZE, PER_CHANNEL = 16, 2      # videos per group, and per channel in each group


def choose(videos, size=SIZE):
    """Same number of explosive (l=2) and weak (l=0). Channels that have both come first and give one of each,
    so a channel is compared with itself; then second videos and the other channels, at most PER_CHANNEL each."""
    by = {l: {} for l in (2, 0)}
    for v in sorted(videos, key=lambda v: -v["x"] if v["l"] == 2 else v["x"]):
        if v["l"] in by:
            by[v["l"]].setdefault(v["c"], []).append(v)
    both = [c for c in by[2] if c in by[0]]
    groups = []
    for l in (2, 0):
        order = both + [c for c in by[l] if c not in both]
        groups.append([by[l][c][i] for part in (both, order[len(both):]) for i in range(PER_CHANNEL) for c in part if i < len(by[l][c])])
    k = min(size, *map(len, groups))
    return groups[0][:k] + groups[1][:k]


def fisher(a, n, b, m):
    """Chance of a gap at least this large if the tag made no difference (two-sided Fisher)."""
    k, total = a + b, comb(n + m, a + b)
    p = lambda i: comb(n, i) * comb(m, k - i) / total if 0 <= k - i <= m else 0
    return min(1, sum(p(i) for i in range(min(n, k) + 1) if p(i) <= p(a) * 1.0000001))


def minutes(ids):
    """Video length in minutes, from the YouTube API (read-only login of tools/youtube-review)."""
    sys.path.insert(0, str(RADAR.parent / "youtube-review"))
    import review
    tok, d = review.access_token(), {}
    for i in range(0, len(ids), 50):
        for v in review.http("https://www.googleapis.com/youtube/v3/videos", dict(part="contentDetails", id=",".join(ids[i:i + 50])), tok)["items"]:
            d[v["id"]] = review.parse_duration(v["contentDetails"]["duration"]) / 60
    return d


def pick(name, out, everything=False):
    data = (RADAR / "data/radar.html").read_text()
    groups = json.loads(data.split('type="application/json">', 1)[1].split("</script>", 1)[0])
    found = [g for k in ("lasting", "news") for g in groups[k] if name.lower() in g["name"].lower()]
    if len(found) != 1:
        sys.exit("matches: " + ("; ".join(g["name"] for g in found) or "none") + ". Give a name that matches one.")
    vs = list(found[0]["list"]) if everything else choose(found[0]["list"])
    if len({v["l"] == 2 for v in vs}) < 2:
        sys.exit("this problem has no explosive videos, or only explosive ones, to compare")
    random.Random(found[0]["name"]).shuffle(vs)
    out.mkdir(parents=True, exist_ok=True)

    def thumb(iv):
        i, v = iv
        f = out / f"{i:03}.jpg"
        f.write_bytes(urllib.request.urlopen(f"https://i.ytimg.com/vi/{v['id']}/mqdefault.jpg", timeout=30).read())
        return str(f)
    with ThreadPoolExecutor(8) as ex:
        files = list(ex.map(thumb, enumerate(vs, 1)))
    for s in range(0, len(files), 30):
        subprocess.run(["montage", "-label", "%t", *files[s:s + 30], "-tile", "5x", "-geometry", "288x162+4+4", "-pointsize", "20", str(out / f"sheet{s // 30 + 1}.png")], check=True)
    mins = minutes([v["id"] for v in vs])
    for v in vs:
        v["min"] = mins.get(v["id"])
    (out / "key.json").write_text(json.dumps({i: v for i, v in enumerate(vs, 1)}, ensure_ascii=False))
    for i, v in enumerate(vs, 1):
        print(i, html.unescape(v["t"]), sep="\t")
    k = sum(v["l"] == 2 for v in vs)
    for f in out.glob('*.jpg'):
        f.unlink()     # already in the sheets
    pairs = {v["c"] for v in vs if v["l"] == 2} & {v["c"] for v in vs if v["l"] != 2}
    print(f"\n{found[0]['name']}: {k} explosive and {len(vs) - k} others, mixed. Channels with both: {len(pairs)}.")


def tally(key, tags, cut=2):
    """cut: the lowest level that counts as having worked. 2: explosive against good + weak. 1: explosive + good against weak."""
    rows = []
    for t in sorted({t for d in tags.values() for t in d}):
        A, B = ([v for v in key.values() if (v["l"] >= cut) == x] for x in (True, False))
        has = lambda vs: [v for v in vs if tags[v["n"]].get(t)]
        a, b = has(A), has(B)
        # inside one channel: does the group that worked have the tag more than the other?
        up = down = 0
        for c in {v["c"] for v in A} & {v["c"] for v in B}:
            rate = [len([v for v in x if v["c"] == c]) / len([v for v in y if v["c"] == c]) for x, y in ((a, A), (b, B))]
            up, down = up + (rate[0] > rate[1]), down + (rate[0] < rate[1])
        rows.append((t, len(a), len(A), len(b), len(B), len({v["c"] for v in (a if len(a) / len(A) >= len(b) / len(B) else b)}), up, down, fisher(len(a), len(A), len(b), len(B))))
    return sorted(rows, key=lambda r: r[-1])


def count(out):
    key, tags = (json.loads((out / f).read_text()) for f in ("key.json", "tags.json"))
    if set(key) != set(tags):
        sys.exit(f"tags.json must have every number: missing {sorted(set(key) - set(tags), key=int)}")
    for i in key:
        key[i]["n"] = i
    middle = sorted(v["a"] for v in key.values())[len(key) // 2]
    for i in key:     # always counted: when newer videos do better, traits that are in fashion look good for free
        tags[i][f"(newer than {middle} days)"] = key[i]["a"] < middle
    cuts = [(2, "EXPLOSIVE against GOOD + WEAK")]
    if any(v["l"] == 1 for v in key.values()) and any(v["l"] == 0 for v in key.values()):
        cuts.append((1, "EXPLOSIVE + GOOD against WEAK"))
    for cut, title in cuts:
        rows = tally(key, tags, cut)
        print(f"\n{title}\ntag\tworked with it\tworked without it\tchannels\tsame channel (for/against)\tchance")
        for t, a, n, b, m, c, up, down, p in rows:
            part = lambda x, y: f"{x}/{y} ({x / y:.0%})" if y else "-"
            print(t, part(a, a + b), part(n - a, n + m - a - b), c, f"{up}/{down}", f"{p:.0%}", sep="\t")
        print(f"{len(rows)} tags tested: about {len(rows) * .05:.1f} would show 5% or less by luck alone.")
    print()
    for l, name in ((2, "EXPLOSIVE"), (1, "GOOD"), (0, "WEAK")):
        for v in sorted((v for v in key.values() if v["l"] == l), key=lambda v: -v["x"]):
            print(name, v["n"], v["id"], f"{v['x']}x", f"{v['v']} views", f"{v['a']} days", v["c"], v["p"], v["t"], sep="\t")


def test():
    v = lambda c, l, x: dict(c=c, l=l, x=x)
    got = choose([v("a", 2, 9), v("a", 2, 8), v("a", 2, 7), v("b", 2, 5), v("a", 0, .5), v("c", 0, .1), v("b", 1, 1.5)])
    assert [(g["c"], g["l"]) for g in got] == [("a", 2), ("a", 2), ("a", 0), ("c", 0)]
    many = [v(c, l, 3 if l else .3) for c in "abc" for l in (2, 0) for _ in range(2)]
    assert {g["c"] for g in choose(many, 3)[:3]} == {g["c"] for g in choose(many, 3)[3:]} == set("abc")
    assert abs(fisher(3, 3, 0, 3) - .1) < 1e-9 and fisher(2, 4, 2, 4) > .999
    key = {str(i): dict(n=str(i), c=c, l=l) for i, (c, l) in enumerate([("a", 2), ("b", 2), ("a", 0), ("b", 0)])}
    assert tally(key, {"0": {"t": True}, "1": {"t": True}, "2": {}, "3": {}})[0][:8] == ("t", 2, 2, 0, 2, 2, 2, 0)
    key["2"]["l"] = 1      # a good video moves to the side that worked only in the second comparison
    tags = {"0": {"t": True}, "1": {"t": True}, "2": {"t": True}, "3": {}}
    assert tally(key, tags)[0][1:5] == (2, 2, 1, 2) and tally(key, tags, 1)[0][1:5] == (3, 3, 0, 1)
    print("ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--test"]:
        test()
    elif len(a) == 3 and a[0] in ("pick", "all"):
        pick(a[1], Path(a[2]), a[0] == "all")
    elif len(a) == 2 and a[0] == "count":
        count(Path(a[1]))
    else:
        sys.exit(__doc__)
