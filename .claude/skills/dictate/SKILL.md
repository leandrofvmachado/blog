---
name: dictate
description: Turn a post the author dictated (spoken, transcribed text) into a Substack-ready draft in the author's own voice. Matches the dictation to its angle in the "Angles" Google Sheet, organizes what is still loose, and writes the post following post-write-agent/writing-profile.md. Use when the user says "/dictate", "vou ditar o post", "transcreve o que eu ditei", pastes a dictation or transcript of a post, or points at a dictation file. Writes only to content/drafts/ and post images to assets/; never publishes, never edits the sheet, never uses git.
---

# Dictate

The author speaks the post; this skill turns the speech into a written post.
The ideas, examples, opinions and order of the argument are the author's. Claude cleans,
organizes and writes, it does not add a thesis.

## Step 1: get the dictation

- Pasted text in the message, or a path to a `.txt`/`.md` transcript.
- An audio file: no transcriber is installed (only `ffmpeg`). Say so and ask for the text.
- Save the raw dictation untouched to `content/drafts/dictation/<slug>-raw.md` before anything else,
  so nothing the author said is lost.
- If the dictation is clearly unfinished (the author says they will keep going), save it and wait.

## Step 2: find the angle

The sheet is the Google Sheet titled **Angles** (Drive search: `title contains 'Angles'`,
spreadsheet mime type). Read `Angles!A1:Z200` with the Sheets MCP. Columns: Angle, Thesis,
Mechanism, Evidence in source, Weak spots, Audience fit, Source video, Channel, Video date,
Link, Date added, Status, Structure to borrow.

- The author names the angle: use that row.
- Otherwise match the dictation to the closest row by Thesis and Mechanism. Say which row you
  picked in one line. If two rows fit or none does, ask before writing.
- If `content/ideas/structures/<angle-slug>.md` exists, read it: it may hold the structure the
  author picked. The dictation still wins over it.
- The row gives context (thesis, weak spots, source link for the trigger paragraph).
  Never take the source's structure ("Structure to borrow" or the video's beats): plagiarism.

## Step 3: read the author

- `post-write-agent/writing-profile.md`: "How a post is built" and the Core traits.
- `knowledge/lente-editorial.md`: what the post must do for the reader.
- Two or three recent posts in `content/posts/` for the real voice (pick by date, newest first).

## Step 4: organize

Speech is out of order. Before writing, map the dictation:

1. List the points the author made, in their words, and drop pure repetition and filler
   ("é...", "então, tipo", false starts, "espera, volta").
2. Find the author's model in what they said (levels, parts, principles, situations). The model
   sets the sections. If the author announced a number of parts, keep it.
3. Order: trigger, what the post is for, understand, then apply, lasting beat, short close
   (profile "How a post is built"). Move points to fit; do not cut a point the author made.
4. Mark what is missing for that shape: no opening line saying what the post is for, a part of the
   model with no example, a claim without evidence, no close. These become TODOs, not invented text.

## Step 5: write

Portuguese, Substack-ready Markdown, file `content/drafts/<slug>.md`:

```
---
title: "<title from the author, or a working title marked in the report>"
date: <today>
slug: <slug>
tags: [<2 to 4, like published posts>]
summary: "<one sentence>"
angle: "<Angle from the sheet>"
---
```

Voice rules (from the profile, Core):
- Keep the author's own phrases, one-liners, analogies and personal stories as spoken.
  Fix only grammar and spoken-language noise. When in doubt, keep their wording.
- Short paragraphs, often one sentence. Talk to the reader with "você". `##` headings.
- 500 to 1,600 words. If the dictation gives more, say what could become another post; do not cut silently.
- Short, firm close: one synthesis sentence, from the author's words when they gave one.
- Never invent numbers, quotes, cases, sources or personal experience. Missing piece:
  `<!-- TODO: ... -->` at the spot.
- A definition, quote or fact the author dictates gets its source found on the web and
  written in the text (author, institution or book, year, link). Never a "fonte: TODO"
  (author, 2026-12-06: "Busca uma aí na internet"). If no source matches the wording, use the
  closest sourced wording and say so in the report. TODOs are only for what only the author has.
- Spoken directions for the video ("aqui eu quero um mapa mental", "põe uma imagem do
  Feynman", "uma lista que vai crescendo") are not post text: they go to the media file and
  to the /video deck.
- English jargon stays, explained once, as the author does.

Images go in the draft itself, not only in a side file. When the author asks for images:
- If `html/` has a slide deck for this post (the video skill's output), screenshot the slides
  that fit with headless Chrome at 1920x1080, every step revealed and the step counter hidden.
  Save them as `assets/<short-name>.png` and embed them in the draft at the matching spot as
  `![alt text describing what the image shows](/<short-name>.png)`, like published posts do.
  At least one image goes in the introduction, right after the opening analogy or question.
- Where no such image exists yet, leave `<!-- IMAGE: what it should show -->` at the spot.

Also write `content/drafts/<slug>-media.md`: per section, one line on each image, diagram,
chart or screen recording that would still help and why (screen recordings, the author's test).

## Step 6: report

Reply with:
- The angle row used and the draft path.
- The sections, one line each.
- What was moved (spoken order vs written order), in 2 to 4 lines.
- Each TODO, one line each: what the author still needs to say.
- Points from the dictation left out of the post, if any, and why.

The author then reviews. When they correct the voice or the structure, add the correction to
`writing-profile.md` only if they ask.

## Rules

- Write only to `content/drafts/` (and `content/drafts/dictation/`), plus post images to `assets/`. Never `content/posts/`.
- Read-only on the sheet: do not change Status unless the author asks.
- Never use git. `content/drafts/` is gitignored.
- The author's ideas only. No new argument, no extra section the author did not speak.
