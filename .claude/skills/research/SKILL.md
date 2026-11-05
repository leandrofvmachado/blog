---
name: research
description: Single-agent research assistant that turns a vague question into scoped research and delivers a cited, self-evaluated report. Use when the user asks to research something, compare options, investigate a topic, or says "/research ...", "pesquisa sobre", "me ajuda a pesquisar". Works alone (no subagents) to keep token use low. Not for writing blog prose; use the outline/draft skills for that.
---

# Research

Turn a vague question into well-scoped research, then deliver a cited report you have checked
yourself. Work alone: do not spawn subagents.

Working files live in `content/research/<slug>/` (`plan.md`, `notes.md`, `report.md`). That folder
is gitignored because the repo is public. Never commit it.

## Phase 1: Clarify (before any searching)

- Do not research yet. Ask at most 4 short questions per round, at most 2 rounds.
- Cover: the goal (what decision will this support?), context (stage, budget, skills, location,
  timeline), constraints, and the desired output (shortlist, comparison, plan, report).
- If the user says they don't know how to ask, offer 3 to 4 multiple-choice options per question.
- When done, restate the scope in 3 to 5 lines and wait for a "yes" before continuing.

## Phase 2: Plan

- Write a brief plan: 3 to 5 sub-questions, preferred sources, and a search budget.
- Budget: simple fact = 3-5 searches; comparison = 8-12; broad research = max 20.
- Save it to `content/research/<slug>/plan.md` so it survives context loss.

## Phase 3: Research loop

- Start with short, broad queries, then narrow. Run independent searches in parallel.
- Prefer primary sources (company reports, official data, studies) over SEO listicles and content
  farms.
- Some sources web search does not reach: Substack, X/Twitter, LinkedIn posts (practitioner and
  startup write-ups, lessons learned). When the topic needs them, use the browser MCP
  (`mcp__chrome-devtools-auto__*`, which attaches to the user's own logged-in Chrome; never the isolated plugin
  `chrome-devtools-mcp` profile) in a NEW tab, leaving the user's tabs alone and closing yours after: open the site's own search, read the
  post page itself, and log the post URL, author and date. Ask in Phase 1 whether the user enabled
  the MCP and is logged in; if not, say so and mark these sources as not covered.
- Hacker News: use the Algolia API with `curl`, no browser needed:
  `curl -s -G https://hn.algolia.com/api/v1/search --data-urlencode "query=<q>" --data-urlencode "tags=story" --data-urlencode "numericFilters=created_at_i><epoch>,points><n>"`.
  Try about 5 differently worded queries (e.g. "agents in production", "lessons from building
  agents", "agent harness", "agent failures"; `tags=ask_hn` for questions). Results are noisy
  (many Launch/Show HN product pages): keep only engineering write-ups, postmortems and high-signal
  threads, and read the linked post (comments are `commentary`). Count each query toward the budget.
- Social posts are weaker evidence than engineering blogs: tag each as `first-hand` (author built
  it) or `commentary`, and do not use a screenshot, thread summary or repost as the source.
- Browse read-only: never post, like, follow, message or connect. Stop on a login wall, captcha
  or rate limit and report it; do not work around it.
- After each batch, write 2 lines in `notes.md`: what you learned, what is still missing.
- Log every finding at the moment you read it, never later from memory. Each entry has:
  the exact URL (plus any tab, selector or query parameter that changes what the page shows,
  e.g. a model-version switch), a verbatim quote (numbers and key wording), and how you read it
  (full page, or search snippet only).
- A finding you did not log this way cannot go in the report. Reopen the source or drop it.
- Stop when the sub-questions are answered or the budget is spent.
- If a tool fails, reword the query or switch sources instead of restarting.
- Never exceed the budget without asking the user.

## Phase 4: Draft

- Write `report.md` from `notes.md`. Every factual claim gets a source link, and the link must
  point to the page where the claim was read, not to a neighbouring page.
- Never invent a source or figure. If something is unverified, say so in one line.
- Mark snippet-only findings as unread in the report.

## Phase 5: Self-evaluate (once per draft)

Score each criterion 0.0 to 1.0 with one sentence of justification:

1. Factual accuracy: do claims match the sources?
2. Citation accuracy: does each link actually support its claim? Match every number and quoted
   claim in `report.md` to a logged quote in `notes.md`; any claim with no logged quote fails.
3. Completeness: are all sub-questions and the user's goal covered?
4. Source quality: primary over secondary?
5. Efficiency: were searches reasonable for the budget?

Give an overall score and PASS/FAIL (pass = every criterion >= 0.7).

- On FAIL, fix only the weak parts with targeted searches, then re-evaluate.
- Maximum 2 revision loops, then deliver with the remaining gaps stated.

## Phase 6: Deliver

Short report in this order: key findings, details, sources, evaluation scores. End with 2 or 3
suggested next questions to narrow the research.

## Rules

- Think about what the user needs, not just what they typed.
- Keep outputs concise; no filler.
