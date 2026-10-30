---
name: audience-pulse
description: Read what AI creators on YouTube are saying and what their audiences answer, and what AI communities on Reddit are discussing. YouTube - for each source in knowledge/fontes-youtube.md (creators + the author's "AI" playlist), collect videos from the last 7 days, download transcripts with yt-dlp, read up to 100 comments per video through the Chrome MCP. Reddit - for each subreddit in knowledge/fontes-reddit.md, take the top posts of the last 7 days and read their top-level comments through the Chrome MCP. Then group everything into themes with the general sentiment, how each source frames each theme, and the main audience reaction. Use when the user says "/audience-pulse", "pulso da audiência", "pulso do reddit", "o que o pessoal está comentando", "ver os comentários dos creators", or asks what themes and opinions are circulating. It only collects and organizes themes and views; it never suggests posts (that is the plan skill).
---

# Audience pulse

Output: a map of **themes** (what is being talked about), **creator framing** (how each one
treats it) and **audience reaction** (what people actually answer). Raw material for later
decisions. **Do not suggest posts, angles or titles.** If asked what to write, point to `plan`.

## Which source

YouTube is the default. If the user says "reddit" (or "pulso do reddit"), run the **Reddit
variant** at the end of this file instead of Steps 1-3; Steps 4-5 and the rules below still
apply. If the user names both, run YouTube first, then Reddit, as two separate reports.

## Before anything else (YouTube)

1. Read `knowledge/fontes-youtube.md`: creators, channel URLs, playlist, window (default 7 days).
   Sources marked "confirmar"/"pendente" are skipped and listed as skipped in the report.
2. Ask nothing if the file is complete. If the user named a subset of creators or a different
   window, use that.
3. Set `RUN=content/ideas/pulse-data/YYYY-MM-DD` (today). It is gitignored; the repo is public,
   so raw comments and transcripts never go anywhere else.

## Rules that protect the account

- Read-only. Never like, comment, subscribe, save, or change anything on YouTube.
- **Slow like a person.** Random pauses, never fixed: 2-6 s between scrolls (already in the
  snippets), 20-60 s between videos (`sleep $((20 + RANDOM % 40))`), 60-120 s between channels.
  One video at a time, never parallel.
- **Own tab.** Open one new page for the run and use only it. Never touch the author's other
  tabs. Page ids shift when tabs open/close: call `list_pages` and re-read the id before
  using it. Close the tab at the end.
- **Stop at the first sign of a block**: CAPTCHA, "unusual traffic", a login/consent wall,
  empty comments where there were some, or HTTP 429. Do not retry. Report what was and was not
  collected and stop.
- Cap per run: ~40 videos. If the sources produce more, take the most viewed per creator and say so.
  There is no per-creator cap: every video in the window counts (a first validation round with a
  limit of 3 per creator was a choice for that round only, not a rule).
- The author's shell aliases `ls` with a header. Never parse `ls` output; use `find` or globs.
- Never `pkill -f` a pattern that also appears in your own command line: it kills your shell.

## Step 1: list the videos

For each creator, open `<canal>/videos` in the run's tab and use the "list videos" snippet in
`browser-snippets.md`. Keep videos inside the window. For the playlist, use the playlist snippet
(all items, no date filter). Save the list to `$RUN/videos.json` (id, title, creator, date text,
views, and the channel's subscriber count when the page shows it). Dedupe (a playlist video can
also be from a listed creator).

## Step 2: transcripts (yt-dlp)

One video at a time, with the **original-language** track of ONE language: `en-orig` for the
English creators, `pt-orig` for the Portuguese ones (the section of `fontes-youtube.md`
tells which). Absolute paths, so it works from any cwd:

```
yt-dlp --write-auto-sub --write-subs --sub-langs "<lang>-orig" --skip-download --sub-format vtt \
  -o "$RUN/vtt/%(id)s" "https://www.youtube.com/watch?v=<id>"
python3 .claude/skills/audience-pulse/clean_vtt.py "$RUN/vtt/<id>.<lang>-orig.vtt" "$RUN/transcripts/<id>.txt"
```

- **Never `.*-orig`.** It matches ~20 languages and fires ~20 requests per video, a burst
  that defeats the pacing rule (seen in the first run). Name the single language.
- **Do not use `en`/`pt` as the language.** YouTube now maps them to the auto-*translated* track,
  which returns HTTP 429. `<lang>-orig` is the original track and works (tested in English and
  Portuguese, yt-dlp 2026.08.19). Reference: yt-dlp issue #13831.
- Do not build file paths with `ls` here: the author's `ls` is an alias that prints a header.
  Use the path above, or `find`.
- If a video has only manual subtitles, `--write-subs` already covers it; if it has none, fall
  back to the transcript snippet in the browser (`browser-snippets.md`), and if that fails
  too, mark the video "sem transcrição" and keep its comments.
- On any 429 or error from yt-dlp, stop using it for the run and switch to the browser
  fallback. Do not loop.
- If yt-dlp itself misbehaves, `yt-dlp -U` first (it lives in `~/.local/bin`).

## Step 3: comments (Chrome)

On each watch page run the comments snippet (up to 100, default "top" sort). Save with
`filePath` to `$RUN/comments/<id>.json`. Record `total` (the video's real comment count) next
to the sample size, since the sample is the top slice, not a random one.

`total` counts replies too; the snippet reads top-level threads only, so "lidos/total" will look
low (e.g. 55 of 106) even when every thread was loaded. Say so in the report, and treat the
sample as exhausted when the loop stops growing.

Clean before reading:
- **Flooding bots.** A burst of near-identical comments with 30+ likes each (seen: "Claudixum")
  is not audience signal. Drop it from sentiment and mention it. Likes alone do not make a
  comment representative.
- Drop the creator's own comments and pinned promo (links, "FREE", sponsor codes) from the
  sentiment, but **note if the video is sponsored**: it changes how the audience reacts.
- Drop pure spam. Generic or bot-like praise ("Great insights!", long polite paraphrases that
  end in a question) counts as low weight, never as a signal.
- Keep likes: a comment with 25 likes speaks for more people than one with 0.

## Step 4: read, one video at a time

Do not cluster from raw text. For each video write a short note `$RUN/notes/<id>.md`
(under ~200 words, in English):

- **Themes** that the creator covers (concrete: "token limits in Claude Code", not "AI").
- **Framing**: hype, tutorial, comparison test, opinion, warning, sponsored.
- **Core claims** (2-4).
- **Audience**: sentiment (positive / negative / mixed), what it reacts to, recurring
  questions, objections, and the **main comment** (the one with most likes, quoted short with
  its likes). Every video gets one, so the report can show it per video.

Read the transcript in full or in large chunks; do not skim only the start.

## Step 4b: the three signals

The pulse reads interest from three signals, and each theme is reported with all of them.
They answer different questions; never merge them into one score.

1. **Views (what people watch).** Clicks are not used: they say nothing meaningful. Per video
   compute **views per day** (`views / age in days`, age from the "N days/hours ago" text; use at
   least 1 day). Videos under 24 h are marked "recent" because their number is still growing.
   Record the channel size (subscribers) per creator in `videos.json`, then normalize so a big
   channel does not win by size alone: **daily views per 1k subs** =
   `views_per_day / (subscribers / 1000)`. Show all three (views/day, subs, normalized) and rank
   by the normalized one. Playlist videos from channels outside the list: same calculation if the
   subscriber count is visible, otherwise views/day only and say so.
2. **Comments (what people ask and how they want it packaged).** Step 3 and 4, unchanged.
3. **How many creators cover the theme (what creators researched before publishing).**
   A theme that several creators picked in the same week has already passed a demand check on
   their side. For each theme count distinct creators and videos, EN and PT-BR separately.

Disagreement between signals is information: a theme that creators cover a lot but with low
normalized views, or one with high normalized views and few creators, goes in the report as it is.

## Step 5: group into themes

From the notes (not the raw files):

1. **Merge repetition.** "Custo", "tokens", "limite do plano", "queimar assinatura" are one
   theme. Name each theme in plain words, specific enough to mean something.
2. For each theme, count how many videos and creators touch it, split EN / PT-BR.
3. For each theme, fill the block of the report below. Themes that only one creator mentions
   stay in a short "isolados" list.
4. Differences are the point: where creators agree, where they disagree, where the audience
   disagrees with the creator, and what the audience asks that nobody answered.

Sentiment is a reading of the comments, not a statistic. Write proportions as rough ("most",
"about half") and always give n.

## Output

Write `content/ideas/pulse-YYYY-MM-DD.md` (gitignored) in English:

```
# Audience pulse · DD/MM to DD/MM

**Coverage:** N videos from M creators (list), K comments read, N without transcript.
**Skipped:** sources skipped and why.

## Top videos by views
(top ~10 by daily views per 1k subs: creator · title · views · age · views/day · subs · daily
views per 1k subs · "recent" if <24 h)

## Theme overview
(table sorted by number of videos, most first: theme · creators (EN/PT) · videos ·
summed views/day of the theme's videos · sentiment)

## Themes (ordered by number of videos, same as the overview)
### <Theme>
- **Summary:** 2-3 sentences: what the theme is and what the week said about it
- **Views:** views/day and daily views per 1k subs of the theme's videos; the standout video
- **Creators' takes:** one bullet per creator/video: `Creator, "<title>"` — framing and thesis
- **Audience sentiment:** positive/negative/mixed, n, why
- **Main comment per video:** one bullet per video: `"<short quote>"` (likes, video, link)
- **Recurring questions and objections:**
  - ...
- **Points of divergence:**
  - creator × audience: ...
  - creator × creator: ...

## Isolated themes
## Unanswered questions
## Sponsored videos (different reaction)
## Videos analyzed
(table: creator · title · date · views · comments read/total · link)
```

Do not add a "who speaks" line (it is redundant with "Creators' takes") nor a limits section.

Reply in English with a short summary (top themes, one line of sentiment each) and the file
path. No suggestions of posts.

## Reddit variant

Same goal and same output shape; only collection and the signals change. Reply in English.

**Browser.** Use the `chrome-devtools-auto` MCP (the author's real, logged-in Chrome). The
`chrome-devtools-mcp` plugin opens a clean profile and Reddit answers it with "Prove your
humanity". Same tab rules as YouTube: open one new page, never touch the author's tabs
(they may already have a Reddit tab open), re-read ids with `list_pages`, close it at the end.

**Setup.** Read `knowledge/fontes-reddit.md` (subreddits, window, posts per subreddit). Set
`RUN=content/ideas/pulse-data/YYYY-MM-DD` (gitignored, same as YouTube; Reddit files go under
`$RUN/reddit/`). Open `https://www.reddit.com/r/<sub>/` in the run's tab; the snippets call
Reddit's own JSON from inside that page, so the author's session is used and nothing leaves it.

**Pacing (as slow as a person).** One request at a time, never parallel. Random pauses, never
fixed: `sleep $((20 + RANDOM % 40))` between posts, `sleep $((60 + RANDOM % 60))` between
subreddits, and a few seconds of jitter inside the snippets. Stop at the first sign of a block
(403, 429, "Prove your humanity", login wall, empty comments where there were some). Do not
retry; report what was and was not collected.

**Step R1: list the posts.** Per subreddit, run the "reddit top posts" snippet in
`browser-snippets.md` (top of the week, up to 100 candidates). Save to `$RUN/reddit/posts-<sub>.json`.
Drop stickied/mod posts, then apply the "Filtro de conteúdo" in `knowledge/fontes-reddit.md`
(humor/meme and news out) using flair and title only, before opening any post. Then apply the
subreddit's rule from the sources file: first N after the filter, or every post above the score
floor. Merge the kept posts into `$RUN/reddit/posts.json` and count what was dropped per
subreddit (humor / news) for the coverage line. No fixed cap: the sources file sets the size.

**Step R2: comments.** For each post run the "reddit top comments" snippet: **top-level
comments only, no replies**, sorted by top, up to 100. Save with `filePath` to
`$RUN/reddit/comments/<postid>.json`. Record `num_comments` (real total, replies included)
next to the sample size, and say in the report that the sample is the top slice of threads.
Clean as in Step 3: drop bots/automod and the author's own comment, mark promotional
posts, low weight for generic praise. Keep scores: a comment with 300 upvotes speaks for more
people than one with 2.

**Step R3: read, then group.** Same as Step 4 and 5, with these changes: the "creator" is the
post (author + subreddit); the post body (`selftext`, and the link/title for link posts) is
what the author said, so claims come from it, not from the title alone; for link and
image/video posts with no text, say the content was not read. Notes go in `$RUN/reddit/notes/<postid>.md`.

**Signals (replace Step 4b for Reddit; still never merged into one score). Number of posts per
theme is the ranking signal; the others describe each theme.**
1. **Upvotes (what people reward).** `score` and `score/day` (age from `created_utc`, at
   least 1 day; under 24 h is "recent"). Normalize like YouTube: **daily score per 1k members** =
   `score_per_day / (members / 1000)`; show all three and rank by the normalized one.
2. **Comments (what people ask).** As Step 3/4.
3. **How many subreddits cover the theme.** Count distinct subreddits and posts per theme.
   Subreddits differ in profile (r/ClaudeCode is users of one tool, r/artificial is general),
   so say which kind of community raised each point. Posts per theme (the ranking above) comes first.

**Ranking of themes (the author's main signal).** Each post counts in ONE theme (its main one), so
the counts add up to the number of posts. Rank themes by that count, most first, in the overview
and in the theme sections. Subreddits marked "vitrine" in `fontes-reddit.md` (people showing their
own projects) are not counted in the ranking: report them in a separate "Vitrine" section after
the ranked themes. Save the post-to-theme map as `$RUN/reddit/themes.json` (`{postid: code}`) so
the counts can be checked.

**Format asked (add to each theme).** One line, "Formato pedido": what commenters ask to see
packaged (tutorial, step-by-step, repo, comparison, "how did you do it"), quoted short, or "none
seen". It is audience demand, not a suggestion of ours.

**Output.** `content/ideas/pulse-reddit-YYYY-MM-DD.md` (gitignored), in Portuguese, the same
template as YouTube with: "Top videos by views" → "Top posts by score" (subreddit · title · score
· age · score/day · comments), "Theme overview" sorted by posts (columns: # · theme · posts ·
subreddits with counts · sentiment · reading), "Creators' takes" → one bullet per post (author +
subreddit), "Videos analyzed" → "Posts analyzed" (id, upvotes, upvotes/day, comments read/total).
Coverage line says N posts of M subreddits, K comments read, dropped humor/news per subreddit. Do
not restate the collection rules in the report or in the reply.

The report ends the theme part with an empty "Minhas notas" section. Only the author fills it
(their own reading of each theme: keep, drop, philosophical, Sunday post, practical...). Write it
only when the author dictates it, verbatim in substance, and never add suggestions of our own.
The next step is the author's: crossing the Reddit ranking with the YouTube pulse to pick a theme.
Same reply format: short summary of the ranked themes, file path, no post suggestions.

## Rules

- Never write to `knowledge/AI/` (that is `weekly-review`'s) or to `content/posts/` or
  `content/drafts/`. Never use git.
- Quote comments short and attribute them (video + likes). Never present a quote as a majority view.
- Claims about a creator come from their transcript, not from the title.
- If a step fails and you improvise, say what you did and what you could not collect.
