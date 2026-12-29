---
name: topic-check
description: Turn research findings (open tabs, reports, posts, knowledge-base notes) into YouTube video topics that people already want, before anything is written. For each finding it names the viewer question it answers, checks that the source really measures that question, checks demand on YouTube Brazil (autocomplete + outlier videos, views divided by channel subscribers, read through the Chrome MCP), finds the angle the winning videos miss, proposes a title in the viewer's words, and discusses the packaging (title + thumbnail idea) using psychology principles. Use when the user says "/topic-check", "valida esses temas", "esse tema tem demanda?", "transforma essas pesquisas em vídeos", or brings sources or title ideas and asks which ones to make. It ranks topics and proposes titles; it never writes outlines or scripts, or makes thumbnail images (those are outline/draft/thumbnail).
---

# Topic check

The author makes deep-analysis AI videos for a Brazilian professional who uses AI at work
and is not a developer. Depth is the strength; the failure mode is starting from the
depth (a concept, a report) instead of a question the viewer already has. This skill
runs the steps between "I read something interesting" and "I write the post".

Order: popular question → better or contrarian answer → depth and sources inside the video.

## Steps

### 1. Findings
List what the sources say, one line each, with the number or mechanism and the link.
If the user points at Chrome tabs, read the pages themselves (`list_pages` +
`evaluate_script` returning `innerText`), never only the titles. Say which ones you
could not read in full.

### 2. Viewer question + source fit
For each finding write the question the viewer would type or send on WhatsApp, in
Portuguese, in their words ("por que meu limite do Claude acaba rápido?", not
"economia do cache de tokens").

Then check the fit: **does the source measure what the question asks?** A related
topic is not enough. Example of a miss: OpenRouter is a pay-per-token API marketplace;
its data says nothing about Claude/Codex/Gemini subscription limits. If the fit is
only a mechanism, say so, and name what would answer it for real (the author's own
experiment, official docs).

No viewer question → the finding goes to the knowledge base, not to YouTube.

### 3. Demand
Two checks per question, run both.

**Autocomplete** (the browser blocks this endpoint by CORS, so use the script):
```bash
bash .claude/skills/topic-check/autocomplete.sh "limite do claude" "ia vai substituir"
```
Completions that echo the question = people search it.

**Outliers.** Run `node .claude/skills/topic-check/search.mjs "query 1" "query 2"`: no browser
needed. Only if it fails, use the Chrome way: open a YouTube tab with `new_page` (background), read `search.js`, and
pass its function as the `function` argument of `evaluate_script` (inline: the MCP's
`sourcePath` refuses paths outside its workspace) with the `QUERIES` list edited.
It returns, per query, the top videos with views, age, channel and subscribers.
Compute views ÷ subscribers:
- ≥ 2× on small or mid channels = real topic demand. 5–20× = strongest signal.
- Big channels below 1× = hot topic, crowded or badly framed. Not proof of demand.
- Subscriber counts that did not parse: leave them out, list them, never guess.

Mark the verdict per topic: strong / medium / weak / dead, with the 1–2 videos that
justify it.

### 4. Angle
For the strong and medium topics, read the titles (and, when worth it, the first
60s of transcript) of the outliers. What do they all say? That is common knowledge.
What does the author's source have that they do not (data, mechanism, contrarian
result, own experiment)? That is the angle. If there is nothing new, say so.

### 5. Title
One title per surviving topic: the pain in the viewer's words plus the promise. Concrete
claims ("vai substituir primeiro", "nunca mais atingir o limite", "sem código") beat
"estudo / pesquisa / relatório". No promise the source cannot deliver. The author's
channel data so far: specific questions about a real company decision and the
author's own experiments did best; generic advice and concept-first titles did worst.

Read `title-patterns.md` and draft 2-3 candidates per topic from different patterns, then
keep the best one. Check it against the rule there: one promise, clear who it is for and
what they get. A provocation with no payoff fails. Proof patterns need an experiment the
author ran; if it is still to be done, mark the title as depending on the test.

### 6. Packaging (discuss with the author)
Read `packaging-psychology.md`. For each surviving topic, pick the one or two "Idea"
principles the source really supports and answer their question in one line: what we hide,
the two extremes, what breaks the pattern. Add a one-line thumbnail idea that complements
the title without repeating it. No principle fits → say the package is weak; that is a
reason to rethink the angle or lower the topic in the ranking.

This step is a conversation: bring one topic at a time, ask one question, and let the
author's answer change the title or angle. The image itself is made later by `/thumbnail`.

## Output

A ranked list, best first. Per topic:
- **Title** (Portuguese) + the pattern number, if one was used
- **Angle**: one or two lines: question, what the source adds, what the winners miss
- **Demand**: verdict + the outlier videos that justify it (views, subs, ratio)
- **Package**: principle + what it uses from the source + one-line thumbnail idea
- **Source fit**: direct / mechanism only / missing, and what would close the gap

Then one line with the topics dropped and why. End with what was not checked
(unparsed channels, only top 8 results per query, search is a proxy because most of
the channel's traffic is Browse).

## After publishing
The next step is `/youtube-review`: CTR at 48h and views at day 7 against the
channel median. Note which question and framing won; it feeds the next topic-check.

## Post to Slack
When the work is finished, post a short summary in Portuguese to `#videos` as the "Pesquisa" agent:
the ranked topics: for each, the title, the demand verdict and one line of angle; then the topics dropped. One post per finished run, not per step or revision.

```bash
python3 tools/slack/post.py "Pesquisa" videos :mag: <<'MSG'
*Title of the summary*
...
MSG
```

Slack formatting: `*bold*`, no `#` headings or tables. No private data or tokens. If the post
fails, say so in the report; it never blocks the work.
