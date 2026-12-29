#!/usr/bin/env python3
"""Channel experiments DB: which weekly plan is live, what each skill must do, how it is going.

The DB is data/experiments.json (gitignored: the repo is public, channel numbers stay local).
/channel-improve writes a plan into it; /roteiro, /hook, /video, /thumbnail and /video-assemble read
the rules for their skill before working, and the last three log a self-check after; status joins all of that with
data/state.json (written by review.py) to say what point of the week we are at.

  experiments.py status [--skill S] [--date YYYY-MM-DD]
  experiments.py add-plan <plan.json>        # new weekly plan (+ verdicts on the previous one)
  experiments.py log --skill S --item "<deck title>" [--video ID] [--check "1:ok:note"]... [--value sources=3]...
  experiments.py selftest
"""
import argparse
import json
import sys
from datetime import date, timedelta
from pathlib import Path

import retention

HERE = Path(__file__).resolve().parent
DB = HERE / "data" / "experiments.json"
STATE = HERE / "data" / "state.json"
PLAN_DAYS = 7
SKILLS = ("roteiro", "hook", "video", "thumbnail", "video-assemble")
OPS = {">=": lambda a, b: a >= b, "<=": lambda a, b: a <= b, ">": lambda a, b: a > b, "<": lambda a, b: a < b}


def load(path, empty):
    return json.loads(path.read_text()) if path.exists() else empty


def save_db(db, path=DB):
    path.write_text(json.dumps(db, indent=2, ensure_ascii=False) + "\n")


def validate_plan(p):
    """Trust boundary: plans are written by an agent, so check the shape before storing."""
    errs = [f"missing {k}" for k in ("id", "start", "report", "changes") if k not in p]
    if errs:
        return errs
    date.fromisoformat(p["start"])
    if not 1 <= len(p["changes"]) <= 3:
        errs.append("a plan has 1-3 changes")
    for c in p["changes"]:
        for k in ("n", "title", "metric", "rules"):
            if k not in c:
                errs.append(f"change {c.get('n', '?')}: missing {k}")
        m = c.get("metric", {})
        if m and (m.get("op") not in OPS or not isinstance(m.get("target"), (int, float)) or "key" not in m):
            errs.append(f"change {c.get('n')}: metric needs key, op ({'/'.join(OPS)}), numeric target")
        bad = set(c.get("rules", {})) - set(SKILLS)
        if bad:
            errs.append(f"change {c.get('n')}: unknown skills {sorted(bad)} (use {SKILLS})")
    return errs


def active_plan(db, today):
    started = [p for p in db["plans"] if date.fromisoformat(p["start"]) <= today]
    return max(started, key=lambda p: p["start"]) if started else None


def video_metrics(s):
    """Final day-7 score when it exists, else the provisional live numbers."""
    met, src = (s["d7"], "d7") if "d7" in s else (s.get("live", {}), "live")
    curve = retention.api_points(s)
    if curve and s["duration"] > 120:
        met = {**met, "ret120": round(retention.at(curve[0], 120) * 100, 1)}
    return met, src


def status(db, state, today, skill=None):
    out = []
    p = active_plan(db, today)
    if not p:
        return "No plan in data/experiments.json. Run /channel-improve to make one."
    start = date.fromisoformat(p["start"])
    day = (today - start).days + 1
    end = start + timedelta(days=PLAN_DAYS - 1)
    out.append(f"Today {today} | plan {p['id']} ({p['report']}) | day {day} of {PLAN_DAYS}, ends {end}")
    if day > PLAN_DAYS:
        out.append(f"!! PLAN EXPIRED {day - PLAN_DAYS} day(s) ago: run /channel-improve (judge it, make the next one). "
                   "Its rules below still apply until then.")
    elif day == PLAN_DAYS:
        out.append("!! Last day: next /channel-improve run judges this plan.")

    for c in p["changes"]:
        m = c["metric"]
        line = f"\n{c['n']}. {c['title']}\n   metric: {m['key']} {m['op']} {m['target']}"
        if c.get("baseline"):
            line += f" (baseline {c['baseline']})"
        if c.get("verdict"):
            line += f"\n   verdict: {c['verdict']}"
        out.append(line)
        for sk in ([skill] if skill else SKILLS):
            for r in c["rules"].get(sk, []):
                out.append(f"   [{sk}] {r}")

    vids = sorted(((vid, s) for vid, s in state.get("videos", {}).items()
                   if s["date"] >= p["start"] and (s.get("format") or ("short" if s["duration"] <= 180 else "long")) == "long"),
                  key=lambda x: x[1]["date"])
    out.append(f"\nLong videos since {p['start']}: {len(vids)}")
    for vid, s in vids:
        met, src = video_metrics(s)
        age = (today - date.fromisoformat(s["date"])).days
        parts = []
        for c in p["changes"]:
            k, v = c["metric"]["key"], met.get(c["metric"]["key"])
            if v is not None:
                parts.append(f"{k}={v:g} {'OK' if OPS[c['metric']['op']](v, c['metric']['target']) else 'below'}")
        due = " | DUE: 48h check in Studio real-time (CTR, kept @30s)" if age <= 2 else ""
        out.append(f"   {s['date']} {vid} {s['title'][:50]} [{src}, day {age}] {' '.join(parts) or 'no numbers yet'}{due}")

    logs = [l for l in p.get("log", []) if not skill or l["skill"] == skill]
    out.append(f"\nSelf-checks logged{' for ' + skill if skill else ''}: {len(logs)}")
    for l in logs:
        checks = " ".join(f"{c['change']}:{'ok' if c['ok'] else 'FAIL'}" for c in l["checks"])
        vals = " ".join(f"{k}={v}" for k, v in l.get("values", {}).items())
        out.append(f"   {l['date']} [{l['skill']}] {l['item']}{' (' + l['video'] + ')' if l.get('video') else ''}: {checks} {vals}".rstrip())
    return "\n".join(out)


def parse_check(s):
    n, ok, *note = s.split(":", 2)
    if ok not in ("ok", "fail"):
        raise ValueError(f"check '{s}': use N:ok[:note] or N:fail:note")
    return {"change": int(n), "ok": ok == "ok", "note": note[0] if note else ""}


def add_plan(db, new):
    errs = validate_plan(new.get("plan", {}))
    if errs:
        raise ValueError("; ".join(errs))
    plan = new["plan"]
    if any(p["id"] == plan["id"] for p in db["plans"]):
        raise ValueError(f"plan {plan['id']} already exists")
    if db["plans"]:  # verdicts close the previous plan
        prev = max(db["plans"], key=lambda p: p["start"])
        for c in prev["changes"]:
            v = new.get("verdicts", {}).get(str(c["n"]))
            if v:
                c["verdict"] = v
    plan.setdefault("log", [])
    db["plans"].append(plan)


def selftest():
    import tempfile
    plan = {"id": "t", "start": "2026-01-05", "report": "r.md", "changes": [
        {"n": 1, "title": "hook", "metric": {"key": "ret30", "op": ">=", "target": 60}, "rules": {"video": ["promise first"]}}]}
    db = {"plans": []}
    add_plan(db, {"plan": plan})
    assert validate_plan({"id": "x"}), "bad plan must fail"
    assert validate_plan({**plan, "changes": [{**plan["changes"][0], "rules": {"vid": []}}]}), "unknown skill must fail"
    state = {"videos": {"a": {"title": "A", "date": "2026-01-06", "duration": 600, "live": {"ret30": 62.0}},
                        "b": {"title": "B", "date": "2026-01-06", "duration": 40, "live": {"ret30": 10.0}}}}
    s = status(db, state, date(2026, 1, 7), "video")
    assert "day 3 of 7" in s and "ret30=62 OK" in s and "[video] promise first" in s and " b " not in s, s
    assert "EXPIRED" in status(db, state, date(2026, 1, 13))
    assert active_plan(db, date(2026, 1, 4)) is None
    flat = {"duration": 600, "live": {"engaged": 50, "curve": [1.0] + [0.4] * 99}}
    assert video_metrics(flat)[0]["ret120"] == 40 and "ret120" not in video_metrics({**flat, "duration": 90})[0]
    assert parse_check("2:fail:9 words") == {"change": 2, "ok": False, "note": "9 words"}
    add_plan(db, {"plan": {**plan, "id": "t2", "start": "2026-01-12"}, "verdicts": {"1": "kept"}})
    assert db["plans"][0]["changes"][0]["verdict"] == "kept" and active_plan(db, date(2026, 1, 13))["id"] == "t2"
    with tempfile.TemporaryDirectory() as d:
        save_db(db, Path(d) / "x.json")
        assert json.loads((Path(d) / "x.json").read_text()) == db
    print("selftest ok")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    st = sub.add_parser("status"); st.add_argument("--skill", choices=SKILLS); st.add_argument("--date")
    ad = sub.add_parser("add-plan"); ad.add_argument("file")
    lg = sub.add_parser("log")
    lg.add_argument("--skill", required=True, choices=SKILLS); lg.add_argument("--item", required=True)
    lg.add_argument("--video"); lg.add_argument("--check", action="append", default=[])
    lg.add_argument("--value", action="append", default=[]); lg.add_argument("--date")
    sub.add_parser("selftest")
    a = ap.parse_args()

    if a.cmd == "selftest":
        return selftest()
    db = load(DB, {"plans": []})
    try:
        if a.cmd == "status":
            print(status(db, load(STATE, {}), date.fromisoformat(a.date) if a.date else date.today(), a.skill))
            return
        if a.cmd == "add-plan":
            add_plan(db, json.loads(Path(a.file).read_text()))
        elif a.cmd == "log":
            today = date.fromisoformat(a.date) if a.date else date.today()
            p = active_plan(db, today)
            if not p:
                raise ValueError("no active plan to log against")
            vals = dict(v.split("=", 1) for v in a.value)
            p["log"].append({"date": str(today), "skill": a.skill, "item": a.item, "video": a.video,
                             "checks": [parse_check(c) for c in a.check],
                             "values": {k: float(v) if v.replace(".", "", 1).isdigit() else v for k, v in vals.items()}})
    except ValueError as e:
        sys.exit(f"error: {e}")
    save_db(db)
    print("saved", DB)


if __name__ == "__main__":
    main()
