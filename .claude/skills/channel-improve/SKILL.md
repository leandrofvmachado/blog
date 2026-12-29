---
name: channel-improve
description: Propose the next week's improvement plan for the author's YouTube channel - exactly 3 changes, each with the reasoning, the evidence from the author's own videos (metrics + full transcripts + thumbnails), what benchmark creators do, concrete steps for the week, and the metric that will show if it worked. Reads the youtube-review report, checks last week's experiments, reads the transcripts of recent videos, and compares against principles drawn from creators the author admires (Canal do Holder, Justin Sung, Leo Cui). Use when the user says "/channel-improve", "plano de melhoria do canal", "o que melhorar no canal essa semana", "o que mudar nos próximos vídeos", or asks why videos are not performing. Technical layer first (hook, title/thumbnail, structure, citations, delivery); style/direction only when asked. It plans; it never edits videos, decks or thumbnails.
---

# Channel improve

The author makes pt-BR AI videos (slide deck + own voiceover, no face-cam).
Growth must come with authority: people should leave a video trusting what they learned. Look like an outsider analyst: evidence over
adjectives, counts over impressions.

## Step 0: where in the week are we

Run `python3 tools/youtube-review/experiments.py status`. The local DB
`tools/youtube-review/data/experiments.json` (gitignored) holds every weekly plan: its
start date, the 3 changes, the rules each skill (/roteiro, /hook, /video, /thumbnail,
/video-assemble) must follow, and the self-checks those skills logged. Status says which day of the plan
today is and joins the plan with `data/state.json`.

- **Day 1-6 of a live plan:** do not make a new plan. Report the status in a few lines:
  day N of 7, videos published since the start with their numbers vs each target, which
  48h checks are due, self-check fails the skills logged. Then stop, unless the user
  explicitly asks for a new plan.
- **Day 7 or later, or no plan:** make the next plan (below).

## Inputs (read in this order, stop reading when you have enough)

1. **Numbers.** Newest `tools/youtube-review/reports/*.md`. If it is older than 1 day,
   run `python3 tools/youtube-review/review.py --no-open` (see the youtube-review skill;
   the user must click Allow in Chrome).
2. **Last experiments.** The status from step 0 (`experiments.md` next to the DB is the
   older log, read-only). For each change from last week: did videos published after it
   beat the ones before on the metric it targeted? Did the skills apply it (the self-check
   log)? A change that was never applied is "not tested", not "dropped". Say kept / dropped /
   inconclusive / not tested (too few views: say so).
   Also read every `reports/retencao-*.md` written since the last plan (newest per video):
   its "Próximo vídeo" test is a candidate change, and its reading of a drop beats a guess.
3. **The author's videos.** For long videos published since the last plan (or the last 5):
   ```bash
   .claude/skills/channel-improve/scripts/transcripts.sh <scratch_dir> <id>...
   ```
   Read every transcript **in full**. Note per video, with timestamps:
   - first 30s: does it restate the title's promise? open a loop? or warm up/disclaim?
   - when the title's promise is actually paid (mm:ss and % of runtime)
   - citations: count; named properly (who, where, year) or vague ("uma pesquisa", "um estudo")?
   - fillers per minute (script prints them), slips left in ("o slide está errado")
   - ending: CTA only, or a pointer to a next video?
   Join with the report's retention (`kept @15s/30s/60s`, avg % viewed) and CTR.
   Look at the thumbnails as a contact sheet at feed size (ffmpeg xstack, ~320px wide).
4. **Benchmarks.** `references/principles.md` (cross-creator principles). Open
   `references/creators/<name>.md` only to quote evidence for a specific point.
5. **The author's own rules.** Memory notes on thumbnails, shorts and video motion, and
   `CONSTITUTION.md`. A change that breaks them is out.

## Pick exactly 3

Rank candidates by (metric impact) x (evidence strength) / (effort in one week). Prefer:
a problem that shows in **every** video over one that shows in one; a metric that gates
the others (CTR gates views, the first 30s gates watch time); something the author can do
inside the current pipeline (/video, /video-assemble, /thumbnail).

Never more than 3: there is one week. Never change two things that move the same metric
unless the plan says which video tests which (one variable per metric per week).

## Each change, in this shape

```
### N. <the principle, one line>
**Why (your numbers):** metric + values across videos; transcript evidence with counts and timestamps.
**What they do:** 1-2 lines of benchmark evidence (creator, count/quote).
**This week:** 2-4 concrete steps, in the author's pipeline.
**Measure:** the metric and the target on the next 2-3 videos (vs channel median).
```

Then one line "Not now:" naming the next candidates, so next week starts there.

## Output

- Write the plan to `tools/youtube-review/reports/plan-<YYYY-MM-DD>.md` (gitignored,
  the repo is public: channel numbers never go in tracked files).
- Store it in the DB: write a JSON file to the scratchpad and run
  `python3 tools/youtube-review/experiments.py add-plan <file>`. It refuses a bad shape.
  ```json
  {"plan": {"id": "YYYY-MM-DD", "start": "YYYY-MM-DD", "report": "reports/plan-YYYY-MM-DD.md",
    "changes": [{"n": 1, "title": "<principle, one line>",
      "metric": {"key": "ret30", "op": ">=", "target": 60}, "baseline": "46-55%", "judge": "next 2-3 long videos",
      "rules": {"video": ["<checkable rule>"], "thumbnail": [], "video-assemble": ["<what to measure in the transcript>"]}}]},
   "verdicts": {"1": "kept: <one line of evidence>", "2": "dropped: ...", "3": "not tested: ..."}}
  ```
  `metric.key` is a `state.json` metric (`ret30`, `ret120` = kept at 2:00, `ctr`, `avg_pct`, `subs`, `views`) or a
  value a skill logs (`sources`). `rules` are the "This week" steps rewritten as rules a
  skill can check on its own output (a count, a position, a yes/no), sent to the skill
  that produces that output. Skill keys: `roteiro`, `hook`, `video`, `thumbnail`, `video-assemble`. What is
  decided in the script (order, when the answer comes) goes to `roteiro` too, not only to `video`. `verdicts` close the previous plan.
- **Graduate kept changes.** A change judged "kept" stops being an experiment: move its
  rules into the target skill's `SKILL.md` as a permanent rule, with the date and the
  evidence in one line, and remove anything there that contradicts it (e.g. a layout rule).
  A "dropped" change: remove anything it added to a skill.
- Reply in chat with the 3 changes, short, in the user's language, plus the file path.

## Self-check (always, before replying)

Check the plan, one line each, fix and re-check what fails:
1. Exactly 3 changes, each with Why (numbers from the report or transcripts, not
   impressions), What they do, This week, Measure.
2. Each Measure has a metric key and a numeric target; no two changes target the same
   metric unless the plan says which video tests which.
3. Each change has at least one rule for the skill that produces the thing it changes,
   and every rule is checkable by that skill alone (no "make it better").
4. Every change from the previous plan has a verdict, with evidence.
5. No channel number went into a tracked file (only `reports/`, `data/` are allowed).
6. `experiments.py status` shows the new plan on day 1 with the rules per skill.

## Updating benchmarks

`references/creators/*.md` are dated snapshots. When one is older than ~3 months or the
user names a new creator, re-run the analysis with a Sonnet subagent per creator: latest
20 long videos (yt-dlp, `.*-orig` subs), every thumbnail viewed, first 90s of every
transcript plus full transcripts of the top performers, 5-8 principles with evidence.
Then refresh `references/principles.md`.
