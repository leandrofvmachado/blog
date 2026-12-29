#!/usr/bin/env python3
"""YouTube improvement routine.

Daily run (youtube-metrics.timer): fetches YouTube Analytics for the channel, applies the
checkpoints below, writes an HTML report to reports/ and opens it.

  48h      early signal (CTR, retention) for videos published 2-4 days ago
  day 7    per-video "score" (metrics over the first 7 days), stored forever
  day 28   long-form only: views, subs, traffic sources over the first 28 days
  weekly   (Mondays) last 7 videos of each format vs the channel median
  monthly  (day 1) channel trends per month and content type

API data lags 1-2 days, so day-7 scores are computed at age >= 9 days and
day-28 at age >= 30. Impressions/CTR come from the Reporting API
(channel_reach_basic_a1), which only has data from the day its job exists.

Usage:
  review.py --auth        one-time OAuth login (needs secrets/client_secret.json)
  review.py               daily run
  review.py --weekly --monthly --no-open
Stdlib only.
"""
import argparse, base64, csv, hashlib, html, io, json, os, re, secrets, statistics
import subprocess, sys, traceback, urllib.error, urllib.parse, urllib.request, webbrowser
from datetime import date, datetime, timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import retention

DIR = Path(__file__).resolve().parent
SECRETS, DATA, REPORTS = DIR / "secrets", DIR / "data", DIR / "reports"
STATE_FILE = DATA / "state.json"
SCOPES = ["https://www.googleapis.com/auth/yt-analytics.readonly",
          "https://www.googleapis.com/auth/youtube.readonly"]
DATA_API = "https://www.googleapis.com/youtube/v3"
ANALYTICS = "https://youtubeanalytics.googleapis.com/v2/reports"
REPORTING = "https://youtubereporting.googleapis.com/v1"
REACH_REPORT = "channel_reach_basic_a1"
# the timer may only see the system Node 18; playwright-core needs 20+, which mise installs
MISE_NODE = Path.home() / ".local/share/mise/installs/node/latest/bin/node"
NODE = str(MISE_NODE) if MISE_NODE.exists() else "node"
TODAY = date.today()

TRAFFIC = {"SUBSCRIBER": "Browse", "RELATED_VIDEO": "Suggested", "YT_SEARCH": "Search",
           "SHORTS": "Shorts feed"}
LONG_COLS = [("ctr", "CTR", "%"), ("impressions", "Impr.", "n"), ("avg_pct", "Avg % viewed", "%"),
             ("avg_dur", "Avg duration", "dur"), ("ret30", "Kept @30s", "%"), ("views", "Views", "n"),
             ("subs", "Subs", "n"), ("new_pct", "New viewers", "%"), ("eng_1k", "Eng./1k", "f")]
SHORT_COLS = [("stayed", "Stayed to watch", "%"), ("engaged", "Engaged views", "n"), ("views", "Views", "n"),
              ("avg_pct", "Avg % viewed", "%"), ("subs", "Subs", "n"), ("shares_1k", "Shares/1k", "f")]
# filled from YouTube Studio (studio.mjs) when the API has no value; Studio counts since publish
STUDIO_KEYS = ("impressions", "ctr", "stayed", "swiped", "new_pct", "returning_pct")


class AuthError(Exception):
    pass


# ---------- HTTP / OAuth ----------

def http(url, params=None, token=None, body=None, form=None, raw=False):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    headers, data = {}, None
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if body is not None:
        data, headers["Content-Type"] = json.dumps(body).encode(), "application/json"
    if form is not None:
        data = urllib.parse.urlencode(form).encode()
    req = urllib.request.Request(url, data=data, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            content = r.read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code} {url.split('?')[0]}: {e.read().decode()[:400]}") from None
    return content.decode() if raw else json.loads(content)


def client():
    f = SECRETS / "client_secret.json"
    if not f.exists():
        raise AuthError(f"Missing {f}. Create a Desktop OAuth client in Google Cloud and save it there.")
    c = json.loads(f.read_text())
    return c.get("installed") or c["web"]


def authorize():
    c = client()

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            if "code" in q or "error" in q:
                self.server.result = q
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Done. You can close this tab.")

        def log_message(self, *a):
            pass

    srv = HTTPServer(("127.0.0.1", 0), Handler)
    srv.result = None
    redirect = f"http://127.0.0.1:{srv.server_port}"
    verifier = secrets.token_urlsafe(64)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    url = c["auth_uri"] + "?" + urllib.parse.urlencode(dict(
        client_id=c["client_id"], redirect_uri=redirect, response_type="code", scope=" ".join(SCOPES),
        access_type="offline", prompt="consent", code_challenge=challenge, code_challenge_method="S256"))
    print("Opening browser for Google login. If it does not open, visit:\n" + url)
    webbrowser.open(url)
    while srv.result is None:
        srv.handle_request()
    if "error" in srv.result:
        sys.exit(f"Auth failed: {srv.result['error'][0]}")
    tok = http(c["token_uri"], form=dict(
        code=srv.result["code"][0], client_id=c["client_id"], client_secret=c["client_secret"],
        redirect_uri=redirect, grant_type="authorization_code", code_verifier=verifier))
    SECRETS.mkdir(exist_ok=True)
    f = SECRETS / "token.json"
    f.write_text(json.dumps({"refresh_token": tok["refresh_token"]}))
    f.chmod(0o600)
    print(f"Saved {f}")


def access_token():
    f = SECRETS / "token.json"
    if not f.exists():
        raise AuthError("Not logged in. Run: python3 tools/youtube-review/review.py --auth")
    c = client()
    try:
        return http(c["token_uri"], form=dict(
            refresh_token=json.loads(f.read_text())["refresh_token"], client_id=c["client_id"],
            client_secret=c["client_secret"], grant_type="refresh_token"))["access_token"]
    except RuntimeError as e:
        raise AuthError(f"Token refresh failed, run --auth again. ({e})") from None


# ---------- Data ----------

def report(tok, start, end, metrics, dims=None, filters=None, **extra):
    p = dict(ids="channel==MINE", startDate=str(start), endDate=str(end), metrics=metrics, **extra)
    if dims:
        p["dimensions"] = dims
    if filters:
        p["filters"] = filters
    r = http(ANALYTICS, p, tok)
    names = [h["name"] for h in r["columnHeaders"]]
    return [dict(zip(names, row)) for row in r.get("rows", [])]


def parse_duration(iso):
    h, m, s = (int(x or 0) for x in re.fullmatch(r"P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso).groups())
    return h * 3600 + m * 60 + s


def list_videos(tok):
    ch = http(f"{DATA_API}/channels", dict(part="contentDetails", mine="true"), tok)["items"][0]
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, page = [], None
    while True:
        p = dict(part="contentDetails", playlistId=uploads, maxResults=50)
        if page:
            p["pageToken"] = page
        r = http(f"{DATA_API}/playlistItems", p, tok)
        ids += [i["contentDetails"]["videoId"] for i in r["items"]]
        page = r.get("nextPageToken")
        if not page:
            break
    videos = []
    for i in range(0, len(ids), 50):
        r = http(f"{DATA_API}/videos", dict(part="snippet,contentDetails,status", id=",".join(ids[i:i + 50])), tok)
        for v in r["items"]:
            if v["status"].get("privacyStatus") != "public":
                continue
            videos.append(dict(id=v["id"], title=v["snippet"]["title"],
                               date=v["snippet"]["publishedAt"][:10],
                               duration=parse_duration(v["contentDetails"]["duration"])))
    return ch["id"], videos


def detect_format(tok, v):
    """'short' or 'long', or None if YouTube does not know yet (no views)."""
    try:
        rows = report(tok, v["date"], TODAY, "views", "creatorContentType", f"video=={v['id']}")
        if rows:
            return "short" if any(r["creatorContentType"].upper() == "SHORTS" for r in rows) else "long"
    except RuntimeError:
        pass
    return None


def video_metrics(tok, v, start, end, state):
    f = f"video=={v['id']}"
    base = "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained,subscribersLost"
    try:
        rows = report(tok, start, end, "engagedViews," + base, filters=f)
    except RuntimeError:  # engagedViews not accepted: fall back without it
        rows = report(tok, start, end, base, filters=f)
    r = rows[0] if rows else {}
    views = r.get("views", 0)
    per1k = lambda x: x / views * 1000 if views else None
    m = dict(views=views, engaged=r.get("engagedViews"), avg_dur=r.get("averageViewDuration"),
             avg_pct=r.get("averageViewPercentage"), subs=r.get("subscribersGained", 0) - r.get("subscribersLost", 0),
             eng_1k=per1k(r.get("likes", 0) + r.get("comments", 0) + r.get("shares", 0)),
             shares_1k=per1k(r.get("shares", 0)))

    traffic = {}
    for t in report(tok, start, end, "views", "insightTrafficSourceType", f):
        k = TRAFFIC.get(t["insightTrafficSourceType"], "Other")
        traffic[k] = traffic.get(k, 0) + t["views"]
    total = sum(traffic.values())
    m["traffic"] = {k: round(n / total * 100) for k, n in sorted(traffic.items(), key=lambda x: -x[1])} if total else {}

    curve = report(tok, start, end, "audienceWatchRatio", "elapsedVideoTimeRatio", f)
    m["curve"] = [round(c["audienceWatchRatio"], 3) for c in curve]
    if curve and v["duration"] > 30:
        target = 30 / v["duration"]
        near = min(curve, key=lambda c: abs(c["elapsedVideoTimeRatio"] - target))
        # sparse curves (few views) have gaps; only trust a point close to 30s
        m["ret30"] = near["audienceWatchRatio"] * 100 if abs(near["elapsedVideoTimeRatio"] - target) <= 0.02 else None
    else:
        m["ret30"] = None

    impr = clicks = 0
    for d, (i, c) in state["reach"].get(v["id"], {}).items():
        if str(start) <= d <= str(end):
            impr, clicks = impr + i, clicks + c
    m["impressions"] = impr or None
    m["ctr"] = clicks / impr * 100 if impr else None
    fill_studio(m, state, v["id"])
    return m


def fill_studio(m, state, vid):
    sv = state.get("studio", {}).get("videos", {}).get(vid, {})
    for k in STUDIO_KEYS:
        if m.get(k) is None and sv.get(k) is not None:
            m[k] = sv[k]


def fetch_studio(state, channel, notes):
    """Refresh Studio-only metrics through the user's Chrome; keep the last values on failure."""
    inp = json.dumps({"channel": channel, "videos": {k: s.get("format") for k, s in state["videos"].items()}})
    try:
        r = subprocess.run([NODE, str(DIR / "studio.mjs")], input=inp, capture_output=True, text=True, timeout=900)
        if r.returncode:
            raise RuntimeError((r.stderr.strip().splitlines() or ["no output"])[-1])
        res = json.loads(r.stdout)
        if len(res["errors"]) > len(state["videos"]) / 2:  # mostly failed: keep the last values
            raise RuntimeError(f"{len(res['errors'])} Studio pages failed, first: {res['errors'][0]}")
        state["studio"] = {"fetched": str(TODAY), "videos": res["videos"], "channel": res["channel"]}
        yesterday = str(TODAY - timedelta(days=1))  # Studio's last 7 days end yesterday
        if res["channel"].get("week_returning") is not None:
            state.setdefault("returning", {})[yesterday] = res["channel"]["week_returning"]
        if res["channel"].get("week_watch_hours") is not None:
            state.setdefault("watch_week", {})[yesterday] = res["channel"]["week_watch_hours"]
        notes += [f"Studio: {e}" for e in res["errors"]]
    except Exception as e:
        last = state.get("studio", {}).get("fetched", "never")
        notes.append(f"Studio not read today ({e}). Allow remote debugging in Chrome when asked. Using Studio values from {last}.")


def sync_reach(tok, state):
    """Download new impressions/CTR daily reports. Returns a status note."""
    jobs = http(f"{REPORTING}/jobs", None, tok).get("jobs", [])
    job = next((j for j in jobs if j["reportTypeId"] == REACH_REPORT), None)
    if not job:
        http(f"{REPORTING}/jobs", token=tok, body={"reportTypeId": REACH_REPORT, "name": "improvement-routine"})
        return "Created the impressions/CTR reporting job. YouTube starts delivering data in about 2 days."
    reports, page = [], None
    while True:
        r = http(f"{REPORTING}/jobs/{job['id']}/reports", {"pageToken": page} if page else None, tok)
        reports += r.get("reports", [])
        page = r.get("nextPageToken")
        if not page:
            break
    seen, new = set(state["reach_seen"]), 0
    for rep in sorted(reports, key=lambda x: x["createTime"]):  # newest last, so restated days win
        if rep["id"] in seen:
            continue
        per_video = {}
        for row in csv.DictReader(io.StringIO(http(rep["downloadUrl"], token=tok, raw=True))):
            d = row["date"]
            d = f"{d[:4]}-{d[4:6]}-{d[6:]}"
            i = float(row["video_thumbnail_impressions"] or 0)
            acc = per_video.setdefault(row["video_id"], {}).setdefault(d, [0, 0])
            acc[0] += i
            acc[1] += i * float(row["video_thumbnail_impressions_ctr"] or 0)
        for vid, days in per_video.items():
            state["reach"].setdefault(vid, {}).update(days)
        state["reach_seen"].append(rep["id"])
        new += 1
    return f"Impressions/CTR: {new} new daily report(s) downloaded." if new else None


def load_state():
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text())
    return {"videos": {}, "reach": {}, "reach_seen": []}


def save_state(state):
    DATA.mkdir(exist_ok=True)
    tmp = STATE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state))
    tmp.replace(STATE_FILE)


# ---------- Routine ----------

def run(tok, state, weekly, monthly):
    out = {"notes": [], "big": None, "new_d7": [], "new_d28": [], "monthly": None, "weekly_channel": None, "retention": {}}
    try:
        note = sync_reach(tok, state)
        if note:
            out["notes"].append(note)
    except RuntimeError as e:
        out["notes"].append(f"Impressions/CTR unavailable: {e}")

    channel, videos = list_videos(tok)
    for v in videos:
        s = state["videos"].setdefault(v["id"], {})
        s.update(title=v["title"], date=v["date"], duration=v["duration"])
        if not s.get("format"):
            s["format"] = detect_format(tok, v)
    fetch_studio(state, channel, out["notes"])

    for v in videos:
        s = state["videos"][v["id"]]
        for key in ("d7", "d28"):  # scores made before Studio data existed
            if key in s:
                fill_studio(s[key], state, v["id"])
        pub = date.fromisoformat(v["date"])
        age = (TODAY - pub).days
        try:
            if age < 9:  # not scored yet: provisional metrics since publish, refreshed daily
                m = video_metrics(tok, v, pub, TODAY, state)
                # API views lag 1-2 days; Studio's count is fresher for recent videos
                studio_views = state.get("studio", {}).get("videos", {}).get(v["id"], {}).get("views")
                m["views"] = max(m["views"] or 0, studio_views or 0)
                s["live"] = m
            else:
                s.pop("live", None)
            if age >= 9 and "d7" not in s:
                s["d7"] = video_metrics(tok, v, pub, pub + timedelta(days=6), state)
                out["new_d7"].append(v["id"])
            if age >= 30 and s.get("format") == "long" and "d28" not in s:
                s["d28"] = video_metrics(tok, v, pub, pub + timedelta(days=27), state)
                out["new_d28"].append(v["id"])
        except RuntimeError as e:
            out["notes"].append(f"{v['title']}: {e}")

    try:
        out["big"] = big_screen(tok, state)
    except RuntimeError as e:
        out["notes"].append(f"Big screen: {e}")
    if weekly:
        try:
            cur = report(tok, TODAY - timedelta(days=9), TODAY - timedelta(days=3), "views,estimatedMinutesWatched,subscribersGained,subscribersLost")
            prev = report(tok, TODAY - timedelta(days=16), TODAY - timedelta(days=10), "views,estimatedMinutesWatched,subscribersGained,subscribersLost")
            out["weekly_channel"] = (cur[0] if cur else {}, prev[0] if prev else {})
        except RuntimeError as e:
            out["notes"].append(f"Weekly channel totals: {e}")
    if monthly:
        # month dimension needs both dates on the 1st of a month
        end = (TODAY.replace(day=1) - timedelta(days=1)).replace(day=1)
        start = (end - timedelta(days=150)).replace(day=1)
        metrics = "views,estimatedMinutesWatched,subscribersGained,subscribersLost"
        try:
            out["monthly"] = report(tok, start, end, metrics, "month,creatorContentType", sort="month")
        except RuntimeError:
            try:
                out["monthly"] = report(tok, start, end, metrics, "month", sort="month")
            except RuntimeError as e:
                out["notes"].append(f"Monthly trends: {e}")
    for vid, s in recent_long(state):
        try:
            line = retention.daily_line(vid, state["videos"])
            if line:
                out["retention"][vid] = line
        except Exception as e:  # an extra line must never cost the whole report
            out["notes"].append(f"Retention {vid}: {e}")
    return out


def recent_long(state):
    """Long videos still in their first 9 days, newest first."""
    return sorted(((vid, s) for vid, s in state["videos"].items()
                   if format_of(s) == "long" and (TODAY - date.fromisoformat(s["date"])).days < 9),
                  key=lambda x: x[1]["date"], reverse=True)


# ---------- Big screen ----------

def weeks_ending(end, n=12):
    """n consecutive 7-day windows, oldest first, the last one ending on `end`."""
    return [(end - timedelta(days=7 * k + 6), end - timedelta(days=7 * k)) for k in range(n - 1, -1, -1)]


def hit_rate(state, fmt_name, asof):
    """(hits, n): of the last 7 videos scored by `asof`, how many beat the median day-7 views."""
    scored = [s for s in state["videos"].values() if format_of(s) == fmt_name and "d7" in s
              and date.fromisoformat(s["date"]) + timedelta(days=9) <= asof]
    if not scored:
        return None
    med = statistics.median(s["d7"]["views"] for s in scored)
    last = sorted(scored, key=lambda s: s["date"], reverse=True)[:7]
    return sum(s["d7"]["views"] > med for s in last), len(last)


def big_screen(tok, state):
    # watch time, weeks ending yesterday: API sums where its data is complete (it lags 2-3 days),
    # Studio's 7-day reading for weeks the API has not caught up on yet
    end = TODAY - timedelta(days=1)
    wk = weeks_ending(end)
    per_day = {r["day"]: r["estimatedMinutesWatched"]
               for r in report(tok, wk[0][0], end, "estimatedMinutesWatched", "day", sort="day")}
    studio_watch = state.get("watch_week", {})
    api_complete = TODAY - timedelta(days=3)
    watch = [studio_watch.get(str(b)) if b > api_complete and str(b) in studio_watch
             else sum(per_day.get(str(a + timedelta(days=d)), 0) for d in range(7)) / 60 for a, b in wk]
    # returning viewers: Studio's 7-day count, the reading closest to each week's end
    hist = state.get("returning", {})
    wk_now = weeks_ending(TODAY - timedelta(days=1))
    returning = [next((hist[d] for d in sorted(hist, reverse=True) if str(a) <= d <= str(b)), None) for a, b in wk_now]
    # scores are already stored, so judge hit rate as of today, not yesterday
    hits = {f: [hit_rate(state, f, b) for _, b in weeks_ending(TODAY)] for f in ("long", "short")}
    return {"watch": watch, "watch_end": str(end), "returning": returning, "hits": hits}


def trend(series):
    """(this week, 4-week average before it, 'up'|'down'|None)."""
    cur = series[-1]
    prev = [x for x in series[-5:-1] if x is not None]
    if cur is None or not prev:
        return cur, None, None
    avg = sum(prev) / len(prev)
    return cur, avg, "up" if cur > avg else "down" if cur < avg else None


def spark(series, w=150, h=34):
    pts = [(i, x) for i, x in enumerate(series) if x is not None]
    if len(pts) < 2:
        return '<svg class="spark" width="150" height="34"></svg>'
    top = max(x for _, x in pts) or 1
    xy = " ".join(f"{i / (len(series) - 1) * w:.1f},{h - 2 - x / top * (h - 4):.1f}" for i, x in pts)
    return f'<svg class="spark" width="{w}" height="{h}"><polyline points="{xy}"/></svg>'


def arrow(direction, avg, kind):
    if direction is None:
        return '<span class="flat">building history</span>' if avg is None else '<span class="flat">= 4-wk avg</span>'
    sym, cls = ("▲", "up") if direction == "up" else ("▼", "down")
    return f'<span class="{cls}">{sym} vs 4-wk avg {fmt(avg, kind)}</span>'


def big_screen_html(big):
    """Returns (html, any_red)."""
    cards, red = [], False
    cur, avg, d = trend(big["watch"])
    red |= d == "down"
    cards.append(f'<div class="kpi"><h3>Weekly watch time</h3><div class="val">{fmt(cur, "f")} h</div>{arrow(d, avg, "f")}'
                 f'{spark(big["watch"])}<small>growth · week ending {big["watch_end"]}</small></div>')
    cur, avg, d = trend(big["returning"])
    red |= d == "down"
    cards.append(f'<div class="kpi"><h3>Returning viewers</h3><div class="val">{fmt(cur, "n")}</div>{arrow(d, avg, "n")}'
                 f'{spark(big["returning"])}<small>audience · Studio, unique returning viewers in the last 7 days</small></div>')
    parts = []
    for f_name, label in (("long", "Long"), ("short", "Shorts")):
        series = big["hits"][f_name]
        share = [h / n if h is not None else None for h, n in (x or (None, None) for x in series)]
        cur, avg, d = trend(share)
        red |= d == "down"
        now = series[-1]
        parts.append(f'<div class="hit"><b>{label} {f"{now[0]}/{now[1]}" if now else "—"}</b> '
                     f'{arrow(d, avg, "pct")}{spark(share)}</div>')
    cards.append(f'<div class="kpi"><h3>Hit rate</h3>{"".join(parts)}'
                 "<small>content · last 7 videos beating the channel median day-7 views</small></div>")
    guide = ('<p class="hint">Rising watch time with flat returning viewers: winning reach, not loyalty. '
             "A falling hit rate usually shows up 1–2 weeks before watch time drops. "
             "Open the diagnosis below when one of the three turns red.</p>")
    return f'<h2>The big screen</h2><div class="kpis">{"".join(cards)}</div>{guide}', red


# ---------- HTML ----------

def esc(x):
    return html.escape(str(x))


def fmt(val, kind):
    if val is None:
        return "—"
    if kind == "%":
        return f"{val:.1f}%"
    if kind == "pct":
        return f"{val:.0%}"
    if kind == "dur":
        return f"{int(val) // 60}:{int(val) % 60:02d}"
    if kind == "f":
        return f"{val:.1f}"
    return f"{val:,.0f}"


def format_of(s):
    """Stored format, or a duration guess until YouTube classifies the video."""
    return s.get("format") or ("short" if s["duration"] <= 180 else "long")


def medians(state, fmt_name, key="d7"):
    """Channel median over final scores only; provisional rows never move it."""
    scored = [s[key] for s in state["videos"].values() if format_of(s) == fmt_name and key in s]
    cols = {c for c, _, _ in LONG_COLS + SHORT_COLS}
    return {c: statistics.median(vals) for c in cols
            if (vals := [m[c] for m in scored if m.get(c) is not None])}


def cell(val, med, kind):
    if val is None or not med:
        return f"<td>{fmt(val, kind)}</td>"
    d = val / med - 1
    cls = "up" if d >= 0.1 else "down" if d <= -0.1 else ""
    return f'<td class="{cls}">{fmt(val, kind)}<small>{d:+.0%}</small></td>'


def studio(vid):
    return f"https://studio.youtube.com/video/{vid}/analytics/tab-overview/period-default"


def video_link(state, vid):
    s = state["videos"][vid]
    return f'<a href="https://youtu.be/{vid}">{esc(s["title"])}</a> <a class="studio" href="{studio(vid)}">Studio</a>'


def table(state, ids, key, cols, med, extra_traffic=False):
    head = "".join(f"<th>{label}</th>" for _, label, _ in cols)
    rows = []
    for vid in ids:
        s = state["videos"][vid]
        live = key not in s  # falls back to provisional metrics
        m = s["live"] if live else s[key]
        note = s["date"]
        if live:
            age = (TODAY - date.fromisoformat(s["date"])).days
            note += f" · day {age}, provisional" + (" · 48h checkpoint" if 2 <= age <= 4 else "")
        tds = "".join(cell(m.get(c), med.get(c), k) for c, _, k in cols)
        traffic = f'<td class="traffic">{esc(" · ".join(f"{k} {p}%" for k, p in m["traffic"].items()))}</td>' if extra_traffic else ""
        rows.append(f'<tr{" class=live" if live else ""}><td>{video_link(state, vid)}<br><small>{note}</small></td>{tds}{traffic}</tr>')
    th_traffic = "<th>Traffic</th>" if extra_traffic else ""
    return f"<table><tr><th>Video</th>{head}{th_traffic}</tr>{''.join(rows)}</table>"


def scoreboard(state, fmt_name, cols):
    med = medians(state, fmt_name)
    by_date = lambda vid: state["videos"][vid]["date"]
    mine = [vid for vid, s in state["videos"].items() if format_of(s) == fmt_name]
    live = sorted((v for v in mine if "d7" not in state["videos"][v] and "live" in state["videos"][v]), key=by_date, reverse=True)
    scored = sorted((v for v in mine if "d7" in state["videos"][v]), key=by_date, reverse=True)[:7]
    ids = live + scored
    if not ids:
        return "<p>No videos yet.</p>"
    med_row = "".join(f"<td>{fmt(med.get(c), k)}</td>" for c, _, k in cols)
    t = table(state, ids, "d7", cols, med, extra_traffic=fmt_name == "long")
    t = t.replace("</table>", f'<tr class="median"><td>Channel median</td>{med_row}{"<td></td>" if fmt_name == "long" else ""}</tr></table>')
    return t


def studio_channel(state):
    st = state.get("studio")
    if not st:
        return ""
    ch = st["channel"]
    split = lambda d: " · ".join(f"{esc(k)} {v:g}%" for k, v in (d or {}).items()) or "—"
    long_traffic = ch.get("long_traffic") or {}
    from_shorts = sum(v for k, v in long_traffic.items() if "shorts" in k.lower())
    shorts_to_long = (f"{from_shorts:g}% of long-form views come from Shorts." if from_shorts
                      else "No Shorts source in long-form traffic: Shorts are not sending viewers to long-form yet.")
    return (f"<h2>Channel, last 28 days (Studio, read {esc(st['fetched'])})</h2><p>Viewers: {split(ch.get('viewers'))}<br>"
            f"Impressions {fmt(ch.get('impressions'), 'n')} · CTR {fmt(ch.get('ctr'), '%')} · Shorts stayed to watch {fmt(ch.get('shorts_stayed'), '%')}<br>"
            f"Long-form traffic: {split(long_traffic)}<br>Shorts traffic: {split(ch.get('shorts_traffic'))}<br>"
            f"<b>Shorts to long-form:</b> {shorts_to_long}</p>")

def render(state, out, weekly, monthly, error=None):
    head = [f"<h1>YouTube review · {TODAY:%a %d %b %Y}</h1>"]
    if error:
        head.append(f'<div class="error"><b>Run failed.</b><pre>{esc(error)}</pre></div>')
    red = True  # no big screen: show the diagnosis open
    if out and out.get("big"):
        html_big, red = big_screen_html(out["big"])
        head.append(html_big)
    parts = []
    for n in (out or {}).get("notes", []):
        parts.append(f'<p class="note">{esc(n)}</p>')

    if out:
        for key, label, ids in (("d7", "New day-7 scores", out["new_d7"]), ("d28", "New day-28 results (long-form)", out["new_d28"])):
            if ids:
                parts.append(f"<h2>{label}</h2>")
                for f_name, cols in (("long", LONG_COLS), ("short", SHORT_COLS)):
                    sel = [v for v in ids if format_of(state["videos"][v]) == f_name]
                    if sel:
                        parts.append(table(state, sel, key, cols, medians(state, f_name, key), extra_traffic=f_name == "long"))

    parts.append("<h2>Videos vs channel median</h2>")
    parts.append('<p class="hint">Shaded rows are provisional: videos under 9 days old, metrics since publish, refreshed daily '
                 "(days 2–4 are the 48h checkpoint for title, thumbnail and hook). They get their final day-7 score at day 9. "
                 "Below them, the last 7 scored videos. The median uses final scores only. "
                 "CTR, impressions, new viewers and Shorts stayed-to-watch come from Studio when the API has no value.</p>")
    if weekly:
        parts.append('<div class="todo"><b>Weekly review.</b> Pick 1–2 changes to test this week. '
                     "Change only one variable (hook, thumbnail style or topic) so you can tell what caused a difference. "
                     "Also check in Studio: content-type split and whether Shorts viewers go on to long-form.</div>")
        if out and out["weekly_channel"]:
            cur, prev = out["weekly_channel"]
            def line(r):
                return (f"{fmt(r.get('estimatedMinutesWatched', 0) / 60, 'n')} h watched · "
                        f"{fmt(r.get('subscribersGained', 0) - r.get('subscribersLost', 0), 'n')} net subs · "
                        f"{fmt(r.get('views'), 'n')} views")
            parts.append(f"<p>Channel, last 7 days of data: {line(cur)}<br><small>previous 7 days: {line(prev)}</small></p>")
    parts.append("<h3>Long-form</h3>" + scoreboard(state, "long", LONG_COLS))
    parts.append("<h3>Shorts</h3>" + scoreboard(state, "short", SHORT_COLS))
    parts.append(studio_channel(state))

    if monthly and out and out["monthly"]:
        parts.append("<h2>Monthly channel trends</h2><table><tr><th>Month</th><th>Type</th><th>Views</th><th>Watch h</th><th>Net subs</th></tr>")
        for r in out["monthly"]:
            parts.append(f"<tr><td>{r['month']}</td><td>{esc(r.get('creatorContentType', 'all'))}</td><td>{fmt(r['views'], 'n')}</td>"
                         f"<td>{fmt(r['estimatedMinutesWatched'] / 60, 'n')}</td><td>{fmt(r['subscribersGained'] - r['subscribersLost'], 'n')}</td></tr>")
        parts.append("</table>")
        last_month = (TODAY.replace(day=1) - timedelta(days=1)).strftime("%Y-%m")
        for f_name, cols in (("long", LONG_COLS), ("short", SHORT_COLS)):
            ids = sorted((v for v, s in state["videos"].items() if s["date"].startswith(last_month) and format_of(s) == f_name and "d7" in s),
                         key=lambda v: -state["videos"][v]["d7"]["views"])
            if ids:
                parts.append(f"<h3>{last_month} {f_name}-form, best first: which topics are winning?</h3>")
                parts.append(table(state, ids, "d7", cols, medians(state, f_name), extra_traffic=f_name == "long"))

    css = """body{font:15px/1.5 system-ui,sans-serif;max-width:1200px;margin:2rem auto;padding:0 1rem;color:#1d1d1f;background:#fafaf7}
h1{font-size:1.5rem}h2{margin-top:2.2rem;border-bottom:1px solid #ddd}table{border-collapse:collapse;width:100%;font-size:14px}
th,td{padding:.4rem .5rem;border-bottom:1px solid #e5e5e5;text-align:right;vertical-align:top}th:first-child,td:first-child{text-align:left}
td small{display:block;color:#888}.up{background:#e6f4ea}.down{background:#fce8e6}.median td{font-weight:600;background:#f0f0ea}tr.live td:first-child{border-left:3px solid #f2b705}tr.live{background:#fffdf3}
.traffic{font-size:12px;text-align:left}.card{background:#fff;border:1px solid #e5e5e5;border-radius:8px;padding:.8rem 1rem;margin:.6rem 0}
.spark polyline{fill:none;stroke:#3367d6;stroke-width:1.5}a{color:#3367d6}.studio{font-size:12px;color:#888}
.note,.hint{color:#666}.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem}
.kpi{background:#fff;border:1px solid #e5e5e5;border-radius:10px;padding:1rem 1.2rem}.kpi h3{margin:0;font-size:.95rem;color:#555}
.kpi .val{font-size:2.2rem;font-weight:700;line-height:1.2}.kpi small{display:block;color:#888;margin-top:.3rem}
.kpi span.up{color:#188038;background:none}.kpi span.down{color:#c5221f;background:none}.flat{color:#888}.hit{margin:.4rem 0}.kpi .spark{display:block;margin-top:.4rem}
.hit b{font-size:1.4rem;margin-right:.4rem}details summary{cursor:pointer;font-size:1.3rem;font-weight:600;margin:2rem 0 .5rem}.todo{background:#fff8e1;padding:.8rem 1rem;border-radius:8px}.error{background:#fce8e6;padding:1rem;border-radius:8px}"""
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>YouTube review {TODAY}</title><style>{css}</style></head><body>{"".join(head)}<details{" open" if red else ""}><summary>Diagnosis: CTR, retention, traffic, per-video tables</summary>{"".join(parts)}</details></body></html>'


def render_md(state, out, error=None):
    """Plain-text twin of the HTML page, for agents (the channel-improve skill reads it)."""
    L = [f"# YouTube review {TODAY}", ""]
    if error:
        L += ["## Error", "```", error.strip(), "```", ""]
    big = (out or {}).get("big")
    if big:
        L += ["## Big screen (this week vs 4-week average)"]
        cur, avg, d = trend(big["watch"])
        L.append(f"- Watch time: {fmt(cur, 'f')} h ({d or 'flat'} vs {fmt(avg, 'f')}), week ending {big['watch_end']}")
        cur, avg, d = trend(big["returning"])
        L.append(f"- Returning viewers (7 days): {fmt(cur, 'n')} ({d or 'flat'} vs {fmt(avg, 'n')})")
        for f_name in ("long", "short"):
            now = big["hits"][f_name][-1]
            L.append(f"- Hit rate {f_name}: {f'{now[0]}/{now[1]}' if now else '—'} beat channel median day-7 views")
        L.append("")
    for f_name, cols in (("long", LONG_COLS), ("short", SHORT_COLS)):
        med = medians(state, f_name)
        L += [f"## {f_name.title()} videos (day-7 score, or live if younger than 9 days)", "",
              "| date | title | " + " | ".join(lbl for _, lbl, _ in cols) + " | kept @15s/30s/60s | traffic |",
              "|---" * (len(cols) + 4) + "|"]
        rows = sorted(((vid, s) for vid, s in state["videos"].items() if format_of(s) == f_name),
                      key=lambda x: x[1]["date"], reverse=True)
        for vid, s in rows:
            m, tag = (s["d7"], "") if "d7" in s else (s.get("live", {}), " (live)")
            c = m.get("curve") or []
            # curve points are evenly spaced over the video; pick the nearest one to each second mark
            kept = "/".join(f"{c[min(len(c) - 1, round(t / s['duration'] * (len(c) - 1)))]:.0%}" if c else "—"
                            for t in (15, 30, 60))
            traffic = ", ".join(f"{k} {v}%" for k, v in (m.get("traffic") or {}).items() if v)
            L.append(f"| {s['date']}{tag} | [{s['title'].strip()}](https://youtu.be/{vid}) | "
                     + " | ".join(fmt(m.get(k), kind) for k, _, kind in cols) + f" | {kept} | {traffic} |")
        L.append("| | **channel median** | " + " | ".join(fmt(med.get(k), kind) for k, _, kind in cols) + " | | |")
        L.append("")
    kept = (out or {}).get("retention") or {}
    if kept:
        L += ["## Retention of recent long videos"] + [f"- {vid}: {line}" for vid, line in kept.items()] + [""]
    return "\n".join(L)


def slack_text(state, out, error=None):
    """Short Portuguese summary for the "Métricas" agent in Slack."""
    if error:
        last = error.strip().splitlines()[-1][:300]  # the full traceback stays in the report
        return f"*Métricas {TODAY:%d/%m}: a rotina falhou*\n`{last}`"
    safe = lambda t: t.strip().replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "/")
    L = [f"*Métricas do canal {TODAY:%d/%m}*"]
    big = (out or {}).get("big")
    if big:
        for label, key, kind, unit in (("Tempo assistido (7 dias)", "watch", "f", " h"),
                                       ("Espectadores que voltaram (7 dias)", "returning", "n", "")):
            cur, avg, d = trend(big[key])
            icon = {"up": ":large_green_circle:", "down": ":red_circle:"}.get(d, ":white_circle:")
            vs = f" (média de 4 semanas: {fmt(avg, kind)}{unit})" if avg is not None else ""
            L.append(f"{icon} {label}: " + (f"*{fmt(cur, kind)}{unit}*{vs}" if cur is not None else "sem dado"))
        hits = [big["hits"][f][-1] for f in ("long", "short")]
        L.append(":dart: Acima da mediana do canal: " + " · ".join(
            f"{name} *{h[0]}/{h[1]}*" if h else f"{name} —" for name, h in zip(("longos", "Shorts"), hits)))
    live = recent_long(state)
    if live:
        L += ["", "*Vídeos longos recentes (ainda parciais)*"]
        for vid, s in live:
            m = s.get("d7") or s.get("live") or {}
            L.append(f"• <https://youtu.be/{vid}|{safe(s['title'])}>: {fmt(m.get('views'), 'n')} views · "
                     f"CTR {fmt(m.get('ctr'), '%')} · retidos aos 30s {fmt(m.get('ret30'), '%')}")
        med = medians(state, "long")
        L.append(f"_Mediana do canal: {fmt(med.get('views'), 'n')} views em 7 dias · CTR {fmt(med.get('ctr'), '%')} · "
                 f"retidos aos 30s {fmt(med.get('ret30'), '%')}_")
        kept = (out or {}).get("retention") or {}
        if kept:
            L += ["", "*Retenção*"] + [f"• {safe(state['videos'][vid]['title'])}: {safe(line)}" for vid, line in kept.items()]
            L.append("_Diagnóstico completo de um vídeo: /retencao_")
    if any(n.startswith("Studio not read") for n in (out or {}).get("notes", [])):
        last = state.get("studio", {}).get("fetched", "nunca")
        L += ["", f":warning: O YouTube Studio não foi lido hoje. Dados do Studio de {last}. O motivo está no relatório."]
    return "\n".join(L)


def post_slack(text):
    """Post as the "Métricas" agent. A Slack problem never fails the review."""
    try:
        r = subprocess.run([sys.executable, str(DIR.parent / "slack" / "post.py"), "Métricas", "videos", ":bar_chart:"],
                           input=text, text=True, encoding="utf-8", capture_output=True, timeout=90)
        if r.returncode:
            print("Slack post failed:", (r.stderr.strip().splitlines() or ["?"])[-1], file=sys.stderr)
    except Exception as e:
        print("Slack post failed:", e, file=sys.stderr)


def open_page(path):
    # a scheduled run may have no desktop session env; point xdg-open at the logged-in session.
    uid = os.getuid()
    env = dict(os.environ)
    env.setdefault("XDG_RUNTIME_DIR", f"/run/user/{uid}")
    env.setdefault("DBUS_SESSION_BUS_ADDRESS", f"unix:path=/run/user/{uid}/bus")
    env.setdefault("WAYLAND_DISPLAY", "wayland-0")
    env.setdefault("DISPLAY", ":0")
    subprocess.Popen(["xdg-open", str(path)], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--auth", action="store_true", help="one-time Google login")
    ap.add_argument("--weekly", action="store_true", help="force weekly section (default: Mondays)")
    ap.add_argument("--monthly", action="store_true", help="force monthly section (default: day 1)")
    ap.add_argument("--no-open", action="store_true")
    a = ap.parse_args()
    if a.auth:
        try:
            return authorize()
        except AuthError as e:
            sys.exit(str(e))
    weekly, monthly = a.weekly or TODAY.weekday() == 0, a.monthly or TODAY.day == 1
    state, out, error = load_state(), None, None
    try:
        out = run(access_token(), state, weekly, monthly)
        save_state(state)
    except AuthError as e:
        error = str(e)
    except Exception:
        save_state(state)  # keep scores computed before the failure
        error = traceback.format_exc()
    REPORTS.mkdir(exist_ok=True)
    path = REPORTS / f"{TODAY}.html"
    path.write_text(render(state, out, weekly, monthly, error))
    path.with_suffix(".md").write_text(render_md(state, out, error))
    print(path)
    post_slack(slack_text(state, out, error))
    if not a.no_open:
        open_page(path)
    if error:
        print(error, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
