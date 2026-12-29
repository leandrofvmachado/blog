---
name: angle-pulse
description: Daily angle hunt on YouTube and blogs. For each source in post-write-agent/angle-sources.md (AI channels, general creators, the author's daily "angles" playlist, blogs), collect new videos and posts, read title + thumbnail + transcript (post text for blogs), and report per video the subject, the angle, the narrative structure and whether the angle is good (per post-write-agent/angle-criteria.md), with the link. AI channels also get topics aggregated, since many videos cover the same release. Use when the user says "/angle-pulse", "pulso de ângulos", "angle pulse", or asks which angles and video structures circulated today. It finds and judges angles; it never suggests posts or writes outlines.
model: sonnet
---

# Angle pulse

Goal: a list of the analyzed videos, each with **subject, angle, structure, angle verdict, link**.
This is angle seeking: what the video is about matters less than *how the author took it*.
Do not suggest posts, titles for the author, or whether the subject is worth copying.

## Setup

- `DAYS`: the number the user gave, else the window in `post-write-agent/angle-sources.md` (1).
- `RUN=content/ideas/angles-data/YYYY-MM-DD` (today) and `SEEN=content/ideas/angles-data/seen.txt`.
  Both gitignored; the repo is public, so transcripts and thumbs stay there.
- Read `post-write-agent/angle-criteria.md` before judging anything.

## Step 1: collect (script, no browser)

```
.claude/skills/angle-pulse/collect.sh post-write-agent/angle-sources.md "$RUN" "$DAYS" "$SEEN"
```

Run it in the background (it pauses 20-60 s between transcripts, like a person) and wait.
It writes `$RUN/videos.tsv` (id, group, lang, channel, upload_date, duration_s, views, availability,
title), `$RUN/thumbs/<id>.jpg`, `$RUN/transcripts/<id>.txt`, and for blogs `$RUN/posts.tsv`
(id, blog, date, url, title) with `$RUN/posts/<id>.txt`. Ids in `$SEEN` are skipped.

- **Members-only videos** stay in the run. Their subtitles usually cannot be downloaded, so they
  end with no transcript: analyze them from title + thumbnail and mark them `members-only` in the note.

- "SEM TRANSCRICAO" for many videos in a row: check `$RUN/vtt/<id>.log`. "Sign in to confirm
  you're not a bot" or 429 means YouTube is blocking; stop and report what was collected. Do not retry.
- Never run yt-dlp in parallel. Never `.*-orig` (see audience-pulse for why).

## Step 2: analyze each video (Sonnet subagents)

Split the videos and blog posts into batches of up to 5 and give each batch to an Agent with `model: sonnet`.
Batches may run in parallel: they only read local files. Each subagent gets: the paths of
`angle-criteria.md`, and per video its row from `videos.tsv`, thumb path and transcript path. It
writes one note per item to `$RUN/notes/<id>.md` and returns only "done <ids>".

Blog posts use the same template with: the post url as link, no duration/views, no Thumbnail
line, and Structure read from the post's sections and argument flow (use word share, not time).

Note template (English, under ~250 words):

```
# <title>
<channel> · <upload_date> · <duration mm:ss> · <views> views · https://www.youtube.com/watch?v=<id>
group: <ai|general|playlist|blog>

- **Subject:** the concrete thing covered ("Gemini 3 Deep Think release", not "AI news").
- **Thumbnail:** text on it and what the image does (face, contrast, before/after, logo...).
- **Angle:** one or two sentences: the stance and the promise, read from title + thumb + narrative
  together. Say when title/thumb promise something the video does not deliver.
- **Structure:** the narrative beats in order, with rough share of the video
  (e.g. 1. hook: cold open on the result (5%) 2. context ... ). Note the hook, where the payoff
  comes, how evidence is used, and how it closes.
- **Evidence used:** own tests, numbers, demos, cases, or "none (opinion only)". Record it so the author can cite or check it; it is not a gate for the quality verdict (see the 2026-11-23 correction in angle-criteria.md).
- **For me (quality):** strong | ok | weak, one line why, naming the criterion from angle-criteria.md. Is it a good angle in itself? Rate the idea (question, mechanism, reframe), not whether the video brought data.
- **For the audience (fit):** yes | medium | no, one line why, per "Audience fit" in angle-criteria.md. Would the author talk about it with their audience? A video not about AI is judged on its angle, not dismissed for the topic: for these, state the real reason the angle is good (the move, reframe or mechanism that could carry to other subjects).
- **Topic key:** (ai group only) short kebab name of the release/news it covers, e.g. `gemini-3-launch`;
  `none` when the video is not about a release.
```

Rules for the subagent: read the transcript in full or in large chunks, never only the start; open
the thumbnail with Read (it is an image); claims come from the transcript, not the title. No
transcript: analyze title + thumb only and write "structure: not read (no transcript)".

## Step 3: report

Read only the notes (not transcripts). Write `content/ideas/angles-YYYY-MM-DD.md`, in English:

```
# Angle pulse · YYYY-MM-DD (window: N days)

**Coverage:** N videos (ai X, general Y, playlist Z), B blog posts, K without transcript
(M of them members-only). Skipped sources and why.

## Strong angles for the audience
(one line each: reason · title · channel · link. Only quality `strong` AND audience fit `yes`, any group.)

## Strong for me, not for the audience
(same format. Quality `strong`, audience fit `no`: research information only.)

## AI: what was released
### <Topic> (N videos)
- **What happened:** 1-3 lines, facts only, merged across the videos.
- **Angles taken:** one bullet per video: `Channel, "title"` — angle — verdict — link
(order topics by number of videos; videos with topic `none` go to "AI: other videos")

## AI: other videos
## General creators
## Playlist
## Blogs
(in these four sections, one block per video: the note's fields from Subject to For the audience,
plus link. Keep Structure as a numbered list.)

## Structures seen
(recurring narrative patterns across today's videos, with which videos use each. Patterns, not rules.)
```

Then append the ids that have a note to `$SEEN` (`find "$RUN/notes" -name '*.md'`, strip path and
`.md`), so tomorrow skips them. Videos without a note stay out of `$SEEN` and are retried.

Reply with: the strong angles for the audience (one line each), the count of strong-for-me-only, the AI topics with video counts, and the report path.

## Rules

- Read-only on YouTube. No browser needed; if listing fails, say so, do not switch to scraping.
- Never write to `knowledge/`, `content/posts/` or `content/drafts/`. Never edit
  `post-write-agent/` unless the author asks (they own criteria and sources). Never use git.
- The author's `ls` prints a header: never parse it; use `find` or globs.
- When the author corrects a verdict in conversation, add it under "Corrections from the author" in
  `angle-criteria.md` only if they ask for it.
