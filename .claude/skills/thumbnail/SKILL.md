---
name: thumbnail
description: Make a YouTube thumbnail (1280x720 PNG) for a video, from its slide deck in html/ and its transcript or post. Starts from who the viewer is and what the video opens with, proposes title + thumbnail pairs built on a curiosity hook (never misleading numbers), builds the chosen one from the approved template, renders it with headless Chrome and checks it at feed size. Use when the user says "/thumbnail", "faz a thumb", "gera thumbnails", "capa do vídeo", or asks for a thumbnail for a video or post. Writes only to html/.
---

# Thumbnail

Input: a video already made, usually `html/<Title>.html` (the /video deck) plus its
transcript (`tools/voiceover/out/<Title>/words_v*.json`, newest version: join the `w`
fields) or the post (`content/drafts/<slug>.md`). Slide text is in `cues.json` next to
the transcript.

Output: `html/thumb-<slug>.html`, `html/thumb-<slug>-1.png` and
`html/thumb-<slug>-small.png` (feed-size preview).

## Step 0: this week's channel experiment (always, before anything else)

Run `python3 tools/youtube-review/experiments.py status --skill thumbnail` from the repo root. It prints which weekly plan from
/channel-improve is live, which day of it today is, and the rules this skill must follow
this week. Those rules override any conflicting rule in this file. Write them down as your
checklist for the final self-check. If it says `PLAN EXPIRED`, tell the user in one line to
run /channel-improve, and keep applying the rules until then. No plan: skip this.

## Steps

1. **Who and why.** Name the viewer and the problem they already feel (e.g. Claude Code
   users whose usage limit runs out). The hook speaks to that problem, not to the topic.
2. **What the video opens with.** Title + thumbnail must name it (e.g. a "PROMPT CACHING"
   tag). Someone who clicks for "saving tokens" and gets 5 minutes of prompt caching
   lecture feels tricked.
3. **Curiosity hook** the video answers: an experiment the author ran, an open question,
   a habit the viewer may have, a counterintuitive result. The thumbnail opens the
   question; it does not give the answer.
4. Propose 2-3 **title + thumbnail pairs**, one line each, plus what part of the video
   each covers. Ask one question: which one to mock. The author often brings the title
   (e.g. a news peg); then build the thumbnail to complement it, not repeat it.
5. Copy `template.html` to `html/thumb-<slug>.html` and swap tag, sentence, chart data
   and marked point.
6. Render: `.claude/skills/thumbnail/render.sh html/thumb-<slug>.html 1`. Look at the
   PNG and `-small.png`; fix overlaps and anything unreadable at 320x180.
7. Open it for the author (`xdg-open html/thumb-<slug>-1.png`) and iterate.
8. Self-check (section below), on the version the author approves.

## Self-check (always, last step before the report)

Check the output against every rule step 0 printed, one line per rule: `ok`, or `fail` and
why, with evidence (slide number, word count, mm:ss). Fix the fails and check again, at most
2 rounds. What still fails goes in the report, so the author decides. Then log one `--check`
per plan change (`ok` only if all its rules pass):

```bash
python3 tools/youtube-review/experiments.py log --skill thumbnail --item "thumb-<slug>" --check "1:ok" --check "2:ok"
```

Put the checklist in the report.

## Layout (approved, `template.html`)

- Top-left: dark **tag** with the topic the video opens with (uppercase, short).
- (While a plan rule caps thumbnail words, the cap wins over the sentence below: keep the tag + 1-4 words.)
- Below it: **one sentence** saying what the video does for the viewer, in plain words,
  e.g. "experimento para descobrir **a melhor janela** para economizar tokens". The key
  phrase in blue. No separate big headline on top of it: one text, not two.
- Bottom: a **chart from the video** (real data, no $ values), one point marked in red,
  axis with 2-3 labels only.
- One thin **arrow** from the key phrase to the marked point.

## Rules

- **Never misleading.** No promise the viewer won't get by watching (e.g. "10× cheaper"
  when they already use caching without knowing). Hard no.
- **No big unanchored numbers.** A dollar value means nothing without context; a shape
  (a U-curve, two bars) with words beats a figure.
- A bare diagram with no words leaves zero context: always tag + sentence.
- 1280x720, in the video's language (usually pt-BR).
- **Background not black** (does not need to be white): warm light `#ece5d6`, ink
  `#1d1d1f`, red `#c8432b` for the marked point, blue `#2f5fd0` for the chart line and
  key phrase. Font: Bricolage Grotesque (bold, condensed).
- Flat shapes; no gradients, glow, emoji, tilted stickers or shock faces.
- 64px+ margins; keep key text off the bottom-right corner (video duration badge).
- Chart curves: compute points from the data (log x-axis for window sizes) and keep
  Bézier control points inside each segment, or the line loops and kinks.
- Fonts live in `fonts/` next to this file; the HTML links them by relative path, so
  the HTML must stay in `html/`.

Approved example: `template.html` = Prompt Caching (2026-12-02), title
"Por que a compactação no Claude mudou pra 400k?".

## Second layout: collage (`template-collage.html`, approved 2026-12-06)

For opinion/skill videos with no chart. The author brought a reference ("learn sh*t fast":
dark grid, yellow border, a character on the left, objects scattered on the right) and chose
this over the light single-drawing version, which he didn't like.

- Dark grid background (`#0b0b0b`, 64px grid), thick yellow border (`#ffd21e`), rounded.
  This overrides "background not black" only for this layout.
- Top: one line, the key word in yellow (e.g. "**indispensável** na era da IA"). It names how
  important the skill is without saying which skill: the title answers nothing either
  ("A skill que vale em qualquer cenário da IA"), the video says it in its first seconds.
- Left: the stick-figure character, a little funny (mortarboard, hand on chin, side-eye,
  raised brow, "hmm…" thought bubble), about 30% smaller than the first try.
- Right: 3-4 drawings from the video's own scenes, upright, not tilted (army with armor,
  12 people with only 2 lit, the mind-map graph, the "IA" car on the road). Keep them small
  enough to leave air; the author removed a fifth one (problem → check) as too much.
- Never paste a meme face or a real person's photo; draw our own character.
- Iterate in small asks: the author adjusts sizes and positions one by one.
