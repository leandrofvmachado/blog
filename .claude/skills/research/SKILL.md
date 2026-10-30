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
