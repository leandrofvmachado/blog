---
name: youtube-review
description: Run the YouTube channel metrics routine (tools/youtube-review/review.py) and read its report. Fetches per-video metrics from the YouTube Analytics API plus YouTube Studio (through the author's Chrome), scores each video at day 7 and day 28 against the channel median, and writes reports/YYYY-MM-DD.html (opened in the browser) and a markdown twin reports/YYYY-MM-DD.md for agents. Use when the user says "/youtube-review", "roda as métricas", "atualiza o relatório do canal", "como está o canal", or asks for the channel's numbers. It reports numbers only; the improvement plan is the channel-improve skill.
---

# YouTube review

A systemd timer (`youtube-metrics.timer`, files `metrics.timer` and `metrics.service`) already runs it at 09:00, or as soon as
the computer is on if 09:00 was missed. It waits up to 1 hour for Chrome to open. Run it by hand when the user asks.

```bash
python3 tools/youtube-review/review.py            # daily run, opens the HTML
python3 tools/youtube-review/review.py --weekly   # force the weekly section (default: Mondays)
python3 tools/youtube-review/review.py --monthly  # force the monthly section (default: day 1)
python3 tools/youtube-review/review.py --no-open  # for agents: read the .md instead
python3 tools/youtube-review/review.py --auth     # one-time Google login (refresh token)
```

Run from the repo root. Chrome shows "Allow remote debugging?" on each run (Studio
scraping through `studio.mjs`): tell the user to click Allow; it waits 5 minutes.

Output: `tools/youtube-review/reports/<date>.html` and `<date>.md`. Read the `.md`.

Every run, timer included, also posts a short summary (or the error) to Slack `#videos` as the
"Métricas" agent, through `post_slack` in `review.py`. Do not post it again by hand.
It includes one retention line per long video under 9 days old (`retention.py`, `daily_line`): people
kept at 0:30 against the channel, no verdict under 30 people. The diagnosis is the retencao skill.

Then run `python3 tools/youtube-review/experiments.py status` and add one line on the
live weekly plan: day N of 7, new videos vs its targets, any 48h check due, or "plan
expired: run /channel-improve".

## How the author wants the numbers read

These come from how the author built the routine; keep them when explaining a report.

- **Three numbers on the big screen, nothing else first.** Weekly watch time (growth),
  weekly returning viewers (audience), hit rate (content: of the last 7 long and last 7
  Shorts, how many beat the channel median day-7 views, shown as "Long x/7 · Shorts y/7").
  Each against the previous 4-week average. CTR, retention and traffic are diagnosis:
  open them when one of the three turns red.
- **Read them together.** Rising watch time with flat returning viewers = reach, not
  loyalty. A falling hit rate shows 1-2 weeks before watch time drops.
- **Judge each video against the channel median, never absolute numbers.**
- **Checkpoints.** 24-48h: CTR, retention, swipe-away (early signal on title, thumbnail,
  hook; Studio real-time by hand, the API lags 1-2 days). Day 7: the video's score.
  Day 28: long-form only (views, subs, traffic). Weekly: last 7 per format vs median,
  pick 1-2 changes. Monthly: topics and formats that win.
- **Change one variable per week** (hook, thumbnail style, or topic) so a difference has
  one cause.
- Videos younger than 9 days show as "live" (provisional); medians use final scores only.
- Studio and API data are mixed and renewed daily; trust both.

## Data and privacy

The repo is public. `secrets/`, `data/`, `reports/` are gitignored: never commit them,
never paste channel numbers into tracked files.

## Gotchas

- API views lag; recent videos use Studio views.
- Studio weekly unique/returning: opening the URL with those metrics in a fresh tab gives
  "Ops! Algo deu errado"; `studio.mjs` adds them through the metric picker.
- Returning viewers history only exists from 2026-12-07 forward (Studio has no custom range).
- Monthly API reports need both dates on the 1st of a month.
