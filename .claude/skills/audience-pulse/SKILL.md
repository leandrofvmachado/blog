---
name: audience-pulse
description: Find the few AI videos worth a deep dive ("poles") and summarize the rest as a short pulse of what is being released and watched. YouTube - for each source in knowledge/fontes-youtube.md (creators + the author's "AI" playlist), list videos from the last 7 days, triage them by title against the pole test in knowledge/exemplos-de-polo.md, download transcripts with yt-dlp only for candidates, read comments through the Chrome MCP only for poles, and confront each pole's ideas with the knowledge base (knowledge/AI/). Reddit - for each subreddit in knowledge/fontes-reddit.md, take the top posts of the last 7 days and read their top-level comments through the Chrome MCP, then group them into themes. Use when the user says "/audience-pulse", "pulso da audiência", "pulso do reddit", "o que o pessoal está comentando", "ver os comentários dos creators", or asks what themes and opinions are circulating. It only collects and organizes; it never suggests posts (that is the plan skill) and never writes to the knowledge base (that is weekly-review).
---

# Audience pulse

Two outputs, in this order of importance:

1. **Poles.** The few videos of the week that go beyond a launch: durable, dense, about how the
   best people work and where AI is going. Each gets a deep dive and is confronted with the
   knowledge base. Most weeks have zero to three. Zero is a valid result.
2. **Pulse.** Everything else, compressed: what is being released, what the audience watches.
   Useful to know, not worth reading in full.

The previous version treated every video the same and ranked themes by how many creators
covered them. That ranking rewards launches (every creator covers the same release in the same
week), so the report filled up with the noise the author does not want. Poles are found by
the test in `knowledge/exemplos-de-polo.md`, never by coverage count.

**Do not suggest posts, angles or titles**, and never present a pole's hook, format or script as
something to reproduce: the author writes in their own voice. Extract the substance and the
effect. If asked what to write, point to `plan`.

## Which source

YouTube is the default. If the user says "reddit" (or "pulso do reddit"), run the **Reddit
variant** at the end of this file instead. If the user names both, run YouTube first, then
Reddit, as two separate reports.

## Before anything else (YouTube)

1. Read `knowledge/fontes-youtube.md`: creators, channel URLs, playlist, window (default 7 days).
   Sources marked "confirmar"/"pendente" are skipped and listed as skipped in the report.
2. Read `knowledge/exemplos-de-polo.md`: the pole test, the examples and the counterexamples.
   The examples calibrate the test; they are not a list of creators to favor.
3. Ask nothing if the files are complete. If the user named a subset of creators or a different
   window, use that.
4. Set `RUN=content/ideas/pulse-data/YYYY-MM-DD` (today). It is gitignored; the repo is public,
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
- Cap per run: ~40 videos listed. There is no per-creator cap. Triage keeps the expensive steps
  (transcripts, comments) to a fraction of that.
- The author's shell aliases `ls` with a header. Never parse `ls` output; use `find` or globs.
- Never `pkill -f` a pattern that also appears in your own command line: it kills your shell.

## Step 1: list the videos

For each creator, open `<canal>/videos` in the run's tab and use the "list videos" snippet in
`browser-snippets.md`. Keep videos inside the window. For the playlist, use the playlist snippet
(all items, no date filter). Save the list to `$RUN/videos.json` (id, title, creator, duration,
date text, views, and the channel's subscriber count when the page shows it). Dedupe (a playlist
video can also be from a listed creator). Compute the view numbers now (see "Views" below).

## Step 2: triage by title (no new requests)

Split `videos.json` into two buckets, using only title, duration and the counterexamples in
`exemplos-de-polo.md`:

- **Pulse:** the subject is a launch, a version, a single product's features, a release-day
  comparison or a news roundup ("X just dropped", "is here", "first look", "I tested", "X vs Y",
  "this week in AI"). Shorts go here too. No transcript, no comments.
- **Candidate:** everything else. **In doubt, candidate.** A playlist video is always a
  candidate: the author chose it.

Save as `$RUN/triage.json` (`{id: "pulse" | "candidate", reason}`) so the split can be checked.

## Step 3: transcripts for candidates, then the pole test

Download transcripts for candidates only, with `fetch_transcripts.sh` (one video at a time,
random pauses, stops on the first 429):

```
printf '%s en\n' <id> <id> | .claude/skills/audience-pulse/fetch_transcripts.sh "$RUN"
```

Use `en` for the English creators and `pt` for the Portuguese ones (the section of
`fontes-youtube.md` tells which). The script asks for the original-language track
(`<lang>-orig`) and cleans it with `clean_vtt.py`. Never pass `.*-orig` (it fires ~20 requests
per video) and never plain `en`/`pt` to yt-dlp (that is the auto-translated track, which returns
429; yt-dlp issue #13831). If yt-dlp misbehaves, `yt-dlp -U` first (it lives in `~/.local/bin`).
If it returns 429, stop using it for the run and use the transcript snippet in
`browser-snippets.md`; if that fails too, mark the video "no transcript" and judge it by title.

Read each candidate's transcript in full or in large chunks (never only the start) and apply
tests 1-4 of `exemplos-de-polo.md`. Record per video which tests pass, with one line of evidence
from the transcript each. Result: **pole**, **one short** (passes 1 and one of 2-4) or **pulse**
(moves to the pulse bucket).

## Step 4: comments for poles and one-short videos

On each watch page run the comments snippet (up to 100, default "top" sort). Save with
`filePath` to `$RUN/comments/<id>.json`. Record `total` (the video's real comment count) next
to the sample size; `total` counts replies and the snippet reads top-level threads only, so
"read/total" looks low even when every thread loaded.

Clean before reading:
- **Flooding bots.** A burst of near-identical comments with 30+ likes each (seen: "Claudixum")
  is not audience signal. Drop it and mention it. Likes alone do not make a comment representative.
- Drop the creator's own comments and pinned promo (links, "FREE", sponsor codes), but **note if
  the video is sponsored**: it changes how the audience reacts.
- Drop pure spam. Generic or bot-like praise ("Great insights!", long polite paraphrases that
  end in a question) counts as low weight, never as a signal.
- Keep likes: a comment with 25 likes speaks for more people than one with 0.

Apply test 5 (the audience confirms the density): look for comments that say they took notes,
will rewatch, saved it, "worth a course", "an hour in 20 minutes". A one-short video with strong
test-5 comments becomes a pole; a pole whose comments say it was thin or recycled goes back to
one short. Say which way it moved and why.

## Step 5: deep dive on each pole

Write `$RUN/notes/<id>.md` per pole, in English:

1. **Core ideas.** 4-8, one line each, as the creator states them (claims come from the
   transcript, never from the title). Keep the creator's reasoning for each, not just the claim.
2. **How the best work.** The method shown: steps, habits, the creator's own setup, or what
   recognized practitioners do, as the video tells it.
3. **The effect.** What the audience says it got, quoted short with likes.
4. **Against the knowledge base.** For each core idea, search `knowledge/AI/` (and
   `knowledge/lente-editorial.md`) for the note it touches and classify it: **confirms**,
   **extends**, **contradicts** or **new**, with the file name. For "contradicts" quote both
   sides. This is a reading for the author; do not edit the notes (that is `weekly-review`).
5. **To verify.** What the video asserts without evidence, numbers it cites, sources it names.
   The author distrusts first and verifies later; give them the list.

## Step 6: the pulse

From titles, triage reasons and view numbers only (no notes, no comments for pulse videos):
group the pulse bucket into themes ("Claude skills launch", "new Gemini model"), count creators
EN/PT and videos per theme, sum views/day. One line of reading per theme, at most. Themes with
one video go in a single "also" line.

## Views (both buckets)

Clicks are not used: they say nothing meaningful. Per video compute **views per day**
(`views / age in days`, age from the "N days/hours ago" text; at least 1 day). Videos under 24 h
are "recent" because their number is still growing. Normalize so a big channel does not win by
size alone: **daily views per 1k subs** = `views_per_day / (subscribers / 1000)`. Playlist videos
from channels outside the list: same calculation if the subscriber count is visible, otherwise
views/day only and say so.

Views describe; they never make a pole. A pole with low views is still a pole; a launch with
huge views is still pulse.

## Output (YouTube)

Write `content/ideas/pulse-YYYY-MM-DD.md` (gitignored) in English:

```
# Audience pulse · DD/MM to DD/MM

**Coverage:** N videos listed from M creators (list); P candidates, T transcripts, Q poles;
K comments read. **Skipped:** sources skipped and why.

## Poles
(zero is fine; if zero, say "No pole this week" and go to the next section)

### <Creator>, "<title>"
link · duration · views/day · daily views per 1k subs · sponsored?
- **Why it is a pole:** the tests it passes, one line of evidence each (transcript or comment)
- **Core ideas:**
  - <idea> — <the creator's reasoning>
- **How the best work:** the method, in steps or habits
- **The effect:** 1-3 audience quotes (likes)
- **Against the knowledge base:**
  - <idea> — confirms | extends | contradicts | new — `knowledge/AI/<file>.md`
- **To verify:** claims, numbers and sources to check

## One short
(one line each: creator · title · link · the test it failed)

## Pulse: what is being released and watched
(table sorted by summed views/day: theme · creators EN/PT · videos · summed views/day · one-line reading)
Also: <single-video themes, comma-separated>

## Videos analyzed
(table: creator · title · date · views · views/day · per 1k subs · bucket (pole/one short/pulse) · link)
```

Reply in English: the poles (title + one line on why each matters) or "no pole this week", one
line on the pulse, and the file path. No post suggestions.

## Reddit variant

Same goal: a map of themes, creator framing and audience reaction. Collection and signals
differ from YouTube. Reply in English.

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
Clean as in Step 4: drop bots/automod and the author's own comment, mark promotional posts, low
weight for generic praise. Keep scores: a comment with 300 upvotes speaks for more people than
one with 2.

**Step R3: read, one post at a time.** Do not cluster from raw text. For each post write a short
note `$RUN/reddit/notes/<postid>.md` (under ~200 words, in English). The "creator" is the post
(author + subreddit); the post body (`selftext`, and the link/title for link posts) is what the
author said, so claims come from it, not from the title alone; for link and image/video posts
with no text, say the content was not read.
- **Themes** the post covers (concrete: "token limits in Claude Code", not "AI").
- **Framing**: hype, tutorial, comparison test, opinion, warning, promotional.
- **Core claims** (2-4).
- **Audience**: sentiment (positive / negative / mixed), what it reacts to, recurring
  questions, objections, and the **main comment** (most upvoted, quoted short with its score).

**Step R4: group into themes.** From the notes (not the raw files):
1. **Merge repetition.** "Custo", "tokens", "limite do plano", "queimar assinatura" are one
   theme. Name each theme in plain words, specific enough to mean something.
2. Each post counts in ONE theme (its main one), so the counts add up to the number of posts.
   Save the post-to-theme map as `$RUN/reddit/themes.json` (`{postid: code}`).
3. Differences are the point: where posts agree, where they disagree, where the audience
   disagrees with the post, and what the audience asks that nobody answered.
4. Sentiment is a reading of the comments, not a statistic. Write proportions as rough ("most",
   "about half") and always give n.

**Signals (never merged into one score). Number of posts per theme is the ranking signal; the
others describe each theme.**
1. **Upvotes (what people reward).** `score` and `score/day` (age from `created_utc`, at
   least 1 day; under 24 h is "recent"). Normalize: **daily score per 1k members** =
   `score_per_day / (members / 1000)`; show all three and rank by the normalized one.
2. **Comments (what people ask).** As Step R2/R3.
3. **How many subreddits cover the theme.** Count distinct subreddits and posts per theme.
   Subreddits differ in profile (r/ClaudeCode is users of one tool, r/ChatGPT is general),
   so say which kind of community raised each point.

**Ranking of themes (the author's main signal).** Rank themes by post count, most first, in the
overview and in the theme sections. Subreddits marked "vitrine" in `fontes-reddit.md` (people
showing their own projects) are not counted in the ranking: report them in a separate "Vitrine"
section after the ranked themes.

**Format asked (add to each theme).** One line, "Formato pedido": what commenters ask to see
packaged (tutorial, step-by-step, repo, comparison, "how did you do it"), quoted short, or "none
seen". It is audience demand, not a suggestion of ours.

**Output.** `content/ideas/pulse-reddit-YYYY-MM-DD.md` (gitignored), in Portuguese:

```
# Pulso do Reddit · DD/MM a DD/MM

**Cobertura:** N posts de M subreddits, K comentários lidos, descartados humor/notícia por subreddit.

## Top posts por score
(subreddit · título · score · idade · score/dia · comentários)

## Visão geral dos temas
(tabela por posts: # · tema · posts · subreddits com contagem · sentimento · leitura)

## Temas (mesma ordem da visão geral)
### <Tema>
- **Resumo:** 2-3 frases
- **Score:** score/dia e por 1k membros dos posts do tema; o post de destaque
- **Posts:** um bullet por post: `autor, r/sub, "<título>"` — enquadramento e tese
- **Sentimento:** positivo/negativo/misto, n, por quê
- **Comentário principal por post:** `"<citação curta>"` (score, post, link)
- **Perguntas e objeções recorrentes:**
- **Divergências:** post × audiência; post × post
- **Formato pedido:**

## Vitrine
## Temas isolados
## Perguntas sem resposta
## Minhas notas
## Posts analisados
(id · upvotes · upvotes/dia · comentários lidos/total · link)
```

Do not restate the collection rules in the report or in the reply. "Minhas notas" stays empty:
only the author fills it (their own reading of each theme: keep, drop, philosophical, Sunday
post, practical...). Write it only when the author dictates it, verbatim in substance, and never
add suggestions of our own. The next step is the author's: crossing the Reddit ranking with the
YouTube pulse to pick a theme. Reply: short summary of the ranked themes, file path, no post
suggestions.

## Rules

- Never write to `knowledge/AI/` (that is `weekly-review`'s) or to `content/posts/` or
  `content/drafts/`. Reading `knowledge/AI/` for the confrontation in Step 5 is expected.
  Never use git.
- Quote comments short and attribute them (video + likes). Never present a quote as a majority view.
- Claims about a creator come from their transcript, not from the title.
- If a step fails and you improvise, say what you did and what you could not collect.
