---
name: angle-structures
description: Read one angle from the author's "Angles" Google Sheet and propose 3 different post structures for it, in the author's way of writing (post-write-agent/writing-profile.md). Each structure is only sections, subsections and a short summary of the reasoning behind that shape. Use when the user says "/angle-structures", "estruturas para o ângulo", "propose structures for this angle", or asks how a post on an angle from the sheet could be built. It never writes post prose, never edits the sheet, never creates drafts.
---

# Angle structures

Goal: 3 distinct structures for one angle, so the author can compare them with their own
(step 4 of the co-writing process in `post-write-agent/writing-profile.md`).
Headings only. No paragraphs, no bullet notes under headings, no example sentences.

## Step 1: get the angle

The sheet is the Google Sheet titled **Angles** (Drive search: `title contains 'Angles'`,
spreadsheet mime type). Read `Angles!A1:Z200` with the Sheets MCP. Columns: Angle, Thesis,
Mechanism, Evidence in source, Weak spots, Audience fit, Source video, Channel, Video date,
Link, Date added, Status, Structure to borrow.

- The user names an angle: use that row.
- Otherwise: the first row with Status `Idea` that has no file yet in `content/ideas/structures/`.
- No row fits: say so and stop.

## Step 2: read the author

Read before proposing:
- `post-write-agent/writing-profile.md`: how the author builds a post (core traits weigh more than weak ones).
- `knowledge/lente-editorial.md`: what the author wants the post to do for the reader.
- Titles and headings of `content/posts/*.md` (`grep -nE '^#{1,4} |^title:'`). If a published post
  already covers the angle, stop and tell the author which post, before proposing anything.

## Step 3: propose 3 structures

Every structure follows "How a post is built" in the profile: the source only as a short trigger,
an opening that says what the post is for, the author's own model as the sections, understand then
apply, a lasting beat, a short close. Start from the question the post answers for the reader's work,
not from the source's subject.

The three must differ in the **model** they build (e.g. levels, principles, verdict with fixed
fields, situations of the reader), not in wording. At most one may try a shape the author has not
used yet, and say so.

Use the row: Thesis and Mechanism give the backbone, Weak spots say what the post must fix
(e.g. needs own numbers). Never use the source's structure ("Structure to borrow" column or the
video's beats): copying it is plagiarism. The source gives the angle; the shape comes from the author.

Headings in Portuguese (the blog's language), like the published posts: `##` sections, `###` subsections.
Keep within the profile's length (500 to 1,600 words): about 3 to 6 sections.

## Step 4: write the file

`content/ideas/structures/<angle-slug>.md`, reasoning in English:

```
# Structures · <Angle>
Source: <Source video> · <Channel> · <Link>
Thesis (from sheet): <Thesis>
Overlap with published posts: <post title and what it already covers, or "none">

## A. <short name of the shape>
**Title:** <working title in Portuguese>

<heading skeleton: ## and ### lines only>

**Why this shape:** 3 to 5 lines. What the reader gets and in what order, which profile traits
it leans on (cite them), which weak spot from the sheet it answers, and the tradeoff.

## B. ...
## C. ...

## How they differ
2 to 4 lines: when to pick each.
```

Reply with the three titles, one line each on the shape, and the file path.

## Rules

- Never write post prose. Never write to `content/drafts/`, `content/posts/`, `knowledge/` or `post-write-agent/`.
- Read-only on the sheet: do not change Status or any cell unless the author asks.
- Never use git.
- When the author corrects a structure, add the correction to `writing-profile.md` only if they ask.
