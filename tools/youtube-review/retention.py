#!/usr/bin/env python3
"""Where a video loses people: retention curve in seconds, next to what was being said.

usage: retention.py <video_id> <dir with <id>*.vtt> [--studio curve.json]
       retention.py --test
Curve: --studio (output of studio-curve.js, fresh) or data/state.json (API, lags 1-2 days).
"""
import html, json, math, re, subprocess, sys
from pathlib import Path

DIR = Path(__file__).resolve().parent
STATE = DIR / "data/state.json"
CAPTIONS = DIR / "data/captions"
TRANSCRIPTS = DIR.parents[1] / ".claude/skills/channel-improve/scripts/transcripts.sh"
MIN_VIEWERS = 30  # below this one drop is 1-3 people: no verdict in the daily summary
SHORT_MARKS = (3, 5, 7, 10, 15, 20, 30, 45, 60)
MARKS = (10, 20, 30, 45, 60, 90, 120, 180, 300)


def secs(clock):
    s = 0
    for part in clock.split(":"):
        s = s * 60 + float(part)
    return s


def mmss(t):
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def from_studio(c):
    pts = [tuple(map(float, p.split(","))) for p in re.findall(r"[\d.]+,[\d.]+", c["d"])]
    return [(x / c["width"] * secs(c["end"]), c["top"] / 100 * (1 - y / c["zero_y"])) for x, y in pts]


def from_api(curve, duration):
    # same time scale as the Studio chart (first point at 0:00): API and Studio return the
    # same 100 values, so any other scale would make one source look worse than the other
    return [(i / (len(curve) - 1) * duration, v) for i, v in enumerate(curve)]


def at(pts, t):
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, a), (t1, b) in zip(pts, pts[1:]):
        if t <= t1:
            return a + (b - a) * (t - t0) / (t1 - t0)
    return pts[-1][1]


def viewers(pts):
    """Each viewer is one step of the curve, so the smallest step is 1/n."""
    steps = [abs(b - a) for (_, a), (_, b) in zip(pts, pts[1:]) if abs(b - a) > 0.002]
    return round(1 / min(steps)) if steps else None


def tail(k, n, p):
    """Chance of k or fewer of n staying if this video were an average one."""
    return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))


def captions(path):
    cues, seen, t = [], set(), 0
    for line in open(path, encoding="utf-8"):
        m = re.match(r"([\d:]+)\.\d+ -->", line)
        if m:
            t = secs(m[1])
            continue
        line = html.unescape(re.sub(r"<[^>]+>", "", line)).strip()
        if line and line not in seen and not line.startswith(("WEBVTT", "Kind:", "Language:")):
            seen.add(line)
            cues.append((t, line))
    return cues


def drops(pts, count=6):
    """Falls in viewers between neighbouring points, joined when they touch."""
    runs = []
    for (t0, a), (t1, b) in zip(pts, pts[1:]):
        if a - b <= 0.002:
            continue
        if runs and runs[-1][1] == t0 and t1 - runs[-1][0] <= 20:
            runs[-1][1:] = [t1, runs[-1][2] + a - b]
        else:
            runs.append([t0, t1, a - b])
    return sorted(sorted(runs, key=lambda r: -r[2])[:count])


def api_points(v):
    """(points, viewers) from state.json, or None when the API has no full curve.
    Sparse curves have gaps and state.json does not keep the positions."""
    m = v.get("d7") or v.get("live") or {}
    if len(m.get("curve") or []) < 95:
        return None
    pts = from_api(m["curve"], v["duration"])
    n = m.get("engaged") or viewers(pts)
    return (pts, n) if n else None


def baseline(vid, videos):
    found = (api_points(v) for k, v in videos.items() if k != vid and v.get("format") == "long")
    return [(n, pts) for pts, n in filter(None, found)]


def is_short(v):
    return (v.get("format") or ("short" if v.get("duration", 999) <= 180 else "long")) == "short"


def channel_at(base, t):
    return sum(n * at(p, t) for n, p in base) / sum(n for n, _ in base)


def daily_line(vid, videos):
    """One Portuguese line for the daily Slack post (review.py); None while there is no curve
    (the API lags 1-2 days)."""
    got, base = api_points(videos[vid]), baseline(vid, videos)
    if not got or not base:
        return None
    pts, n = got
    if n < MIN_VIEWERS:
        return f"só {n} pessoas na curva, cedo para concluir"
    k, p = min(n, round(at(pts, 30) * n)), min(channel_at(base, 30), 1)
    icon, verdict = ((":large_green_circle:", "na média ou acima") if k >= p * n else
                     (":red_circle:", "pior que o canal") if tail(k, n, p) < 0.05 else
                     (":white_circle:", "abaixo, mas pode ser acaso"))
    line = f"{icon} {k} de {n} ficaram aos 0:30, a média do canal seguraria {p * n:.0f} ({verdict})"
    # the opening always loses people; the fall after 0:45 is the one worth pointing at
    late = [d for d in drops(pts, 100) if d[0] >= 45 and d[2] * n >= 3]
    if late:
        t0, t1, d = max(late, key=lambda r: r[2])
        line += f". Maior queda depois da abertura: {mmss(t0)}-{mmss(t1)}, ~{d * n:.0f} pessoas"
        said = " ".join(s for t, s in fetch_captions(vid) if t0 - 5 <= t <= t1)
        if said:
            line += f", na fala \"{said[:120].strip()}...\""
    return line


def fetch_captions(vid):
    """Captions of a video, downloaded once. No captions is fine: the line goes without the quote."""
    if not list(CAPTIONS.glob(f"{vid}*.vtt")):
        try:
            subprocess.run([str(TRANSCRIPTS), str(CAPTIONS), vid], capture_output=True, timeout=60)
        except (OSError, subprocess.TimeoutExpired):
            return []
    vtt = sorted(CAPTIONS.glob(f"{vid}*.vtt"))
    return captions(vtt[0]) if vtt else []


def main():
    vid, folder = sys.argv[1], Path(sys.argv[2])
    videos = json.loads(STATE.read_text())["videos"]
    if "--studio" in sys.argv:
        c = json.loads(Path(sys.argv[sys.argv.index("--studio") + 1]).read_text())
        if c.get("id") != vid:
            sys.exit(f"the Studio curve is for {c.get('id')}, not {vid}")
        pts, n = from_studio(c), None
    else:
        got = api_points(videos[vid])
        if not got:
            sys.exit("no full API curve yet: read it from Studio (see the retencao SKILL.md)")
        pts, n = got
    n = n or viewers(pts)
    if not n:
        sys.exit("flat curve: cannot tell how many viewers it has")

    short = is_short(videos.get(vid, {}))
    base = [] if short else baseline(vid, videos)  # the baseline is long videos only
    total = sum(w for w, _ in base)
    print(f"{vid}: n={n} viewers in the curve | " + (
        "Short: people who swiped away are not in this curve\n" if short else
        f"channel baseline: {len(base)} long videos, n={total}\n"))
    print("second | this video | channel (weighted) | channel min-max")
    for t in SHORT_MARKS if short else MARKS:
        if t > pts[-1][0]:
            break
        line = f"{mmss(t):>6} | {at(pts, t):6.0%}"
        if base:
            vals = [at(p, t) for _, p in base]
            mean = channel_at(base, t)
            line += f" | {mean:6.0%} | {min(vals):.0%}-{max(vals):.0%}"
        print(line)
        if t == 30 and base:
            p30 = min(mean, 1)
    if base:
        k = min(n, round(at(pts, 30) * n))
        p = tail(k, n, p30)
        verdict = ("not worse than the channel" if k >= p30 * n else
                   "real: worse than the channel" if p < 0.05 else "worse, but not proven: could be chance")
        print(f"\nkept at 0:30: {k} of {n}; an average video keeps {p30 * n:.1f}. p={p:.2f} -> {verdict}")

    lost = min(pts[0][1], 1) - pts[-1][1]
    if lost > 0 and not short:
        print(f"share of the whole loss that happens before 0:45: {(min(pts[0][1], 1) - at(pts, 45)) / lost:.0%}")
    vtt = sorted(folder.glob(f"{vid}*.vtt"))
    cues = captions(vtt[0]) if vtt else []
    groups = [("biggest drops", drops(pts))]
    if not short:  # the opening fills the list above and hides the drops of the middle
        groups.append(("biggest drops after the opening", drops([p for p in pts if p[0] >= 45], 3)))
    for title, found in groups:
        print(f"\n{title} (people react to what came 0-5 s before):")
        for t0, t1, d in found:
            said = " ".join(s for t, s in cues if t0 - 5 <= t <= t1)
            print(f"  {mmss(t0)}-{mmss(t1)}  -{d:.0%} (~{d * n:.0f} people)  {said if len(said) < 420 else said[:200] + ' [...] ' + said[-200:]}")


def test():
    c = {"d": "M0,0L50,38L100,38", "top": 100, "zero_y": 76, "width": 100, "end": "1:40"}
    pts = from_studio(c)
    assert pts == [(0, 1), (50, 0.5), (100, 0.5)]
    assert at(pts, 25) == 0.75 and viewers(pts) == 2
    assert drops(pts) == [[0, 50, 0.5]]
    assert from_api([1, 0.5, 0.5], 100) == pts
    assert abs(tail(0, 2, 0.5) - 0.25) < 1e-9 and secs("1:02:03") == 3723
    def video(kept, n):  # falls to `kept` at once, then loses 5 of 100 people at half time
        return {"format": "long", "duration": 1000,
                "live": {"engaged": n, "curve": [1.0] + [kept] * 49 + [kept - 0.05] * 50}}
    global fetch_captions
    fetch_captions = lambda vid: [(500, "fala")]  # no network in the test
    vids = {"base": video(0.6, 100), "bad": video(0.4, 100), "good": video(0.7, 100), "few": video(0.4, 10),
            "new": {"format": "long", "duration": 1000}}
    only = lambda k: daily_line(k, {"base": vids["base"], k: vids[k]})
    assert "pior que o canal" in only("bad") and '"fala' in only("bad") and "~5 pessoas" in only("bad")
    assert "na média ou acima" in only("good")
    assert "cedo" in only("few") and only("new") is None
    assert is_short({"format": "short"}) and is_short({"duration": 40})
    assert not is_short({"format": "long", "duration": 100}) and not is_short({})
    print("ok")


if __name__ == "__main__":
    test() if sys.argv[1:] == ["--test"] else main() if len(sys.argv) > 2 else sys.exit(__doc__)
