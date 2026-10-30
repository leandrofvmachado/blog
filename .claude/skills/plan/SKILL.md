---
name: plan
description: Plan the week's three posts (Monday, Wednesday, Friday) for the blog/newsletter. Looks at what was already published, at the audience's demand and at what the week changed in the author's knowledge base (knowledge/AI/, filled by the weekly-review skill), then proposes one topic per slot. When the week brought nothing useful, it goes to the knowledge base for a subject to talk about. Use when the user says "/plan", "planejar a semana", "temas da semana", "o que publicar essa semana", or asks for post ideas for the coming days. Runs BEFORE the idea/outline pipeline; it never writes outlines or prose.
---

# Plan

Propose the three posts of the week. Output is a plan, not content: no outlines, no drafts,
no files under `content/drafts/` or `content/posts/`.

The reference for how a plan looks is `content/ideas/plan-2026-10-19.md`. Follow its shape.

## Hard rule: stay at the level of the week

This skill decides **which topic goes in which slot and why**. It must NOT go into the specifics
of how a post will be made: test method, metrics, how to compare, prompt design, structure,
sections. That is `outline` and later stages. This applies to what you write in the plan file
and to what you ask or say in the conversation. The only exception: the problem is poorly
defined, meaning a slot cannot be filled or its goal is unclear without the detail. When in
doubt, do not dig in; move on.

## The rule: 3 posts, 3 funnel stages

Publishing days are **Monday, Wednesday, Friday** (gaps of 48h, 48h, 72h). Newsletter issues
count toward the three. Each slot is a stage of the funnel, so each post does a different job
for the reader:

| Day | Stage | Job | What it is |
|-----|-------|-----|-----------|
| Mon | **Topo** | Attract new readers | Treats the subject lightly and accessibly, to reach more people. Often tied to something that already happened (launch, a creator's measurement, a trend), but never depends on a test the author still has to run |
| Wed | **Meio** | Explain in detail | Goes deep with the technical part: tutorial, concept or step-by-step that stays useful for months |
| Fri | **Fundo** | Make the reader come back and apply something | Gives something the reader can use with AI in their day-to-day, and a reason to return next week. There is no product, so the conversion is not a sale: it is **returning to read** and **applying something**. The more it helps with AI, the better. Opinion or behind-the-scenes only counts if it leaves the reader doing something differently (a step, a template, a prompt, or a criterion for deciding) |

The author's **voice** is not a slot: it lives in how all three posts are written. What only the
author has (experiments, decisions, what was learned) is raw material that can feed any stage.

The three posts of a week may share one **theme** (a through-line the author likes). Each post
still needs its own angle and its own stage.

Guidelines:
- A big launch overrides the calendar: it takes the Monday slot, or pushes the Wednesday post to
  next week. Say so explicitly when it happens.
- Prefer one post per stage. If the last 2-3 weeks leaned on one stage, rebalance.
- Friday often depends on something the author still has to test, and tests take time. When it
  does, say so in the Friday entry and leave it open until the author says it is ready.
- Recommend keeping **1 post in reserve** (a Wednesday-type post, which stays useful, already
  drafted) so the rhythm survives a busy week. Flag when there is none.
- Newsletter issues are usually a mix; if one is planned, say which slot it fills and which
  stage it plays (a newsletter can be topo on top and meio inside).

## Steps

1. **Anchor the dates.** Take today's date, find the Monday of the target week (the coming one
   if today is Thursday-Sunday, otherwise the current one), and list the three dates.
   If the user names a week, use that.

2. **See what was published.** Read frontmatter + headings (`##`/`###`) of `content/posts/`,
   most recent first. Cover at least the last ~6 weeks. Also read `content/drafts/` and
   `content/ideas/backlog.md` (if it exists) for work already in progress. Note:
   - topics and angles already covered (don't repeat; deepen or follow up instead)
   - promises to the reader ("no próximo post eu mostro...") that are still unfulfilled
   - the funnel-stage balance of recent weeks
   - which `matriz.md` cells (verb × negócio / CLT / pessoal) were hit and which are untouched

3. **Learn how the author looks at subjects.** Read `knowledge/lente-editorial.md` first, then
   `.claude/skills/evaluate/CONSTITUTION.md` and skim 2-3 recent posts. The lente wins when they
   disagree. In short: productivity with agents that leads to growth (work, studies, business);
   connect and aggregate instead of loose items; structure over showcase; long horizon; "action"
   is not a command; mercado e regulação stay out; new models of similar level update a
   recommendation instead of becoming a post.

4. **Start from demand, not from what seems important.** Read the latest `content/ideas/pulse-*.md`
   (if older than ~10 days, say so and suggest running `audience-pulse`). Take from it:
   - which themes draw the most clicks, and how the titles that drew them are packaged
   - how many creators cover each theme, and what the audience asks that nobody answered
   - the author's own notes of what people ask for (ideas he jotted down while reading the sweep)

   Every candidate topic needs a demand signal, but the plan only states whether the theme is
   **rising** ("em alta") or **always hot** ("sempre em alta"). A topic that only the author or the
   knowledge base finds relevant goes to "Reservas", not to a slot.
   **Filter for the obvious:** drop themes people already know or do not want to read about
   ("where do tokens go", "how to measure your usage"). Ask of each title: would someone click on it?

5. **Read the knowledge base, not the news.** The news was already discussed with the author in
   `weekly-review`. List `knowledge/AI/` and read the assuntos, noting:
   - which assuntos were created or touched this week (new evidence, new connections, changed status)
   - which assuntos have strong evidence and connections but were never turned into a post
   - links between assuntos: the connections are usually the best posts

   Two modes:
   - **Main mode:** the week touched assuntos. Build the slots from them, favoring a thesis that
     connects several pieces of evidence over a single news item.
   - **Reserve mode:** the week touched nothing useful (expected to happen often). Pick from the
     base the assuntos most worth saying to people now. Say which mode was used in the reply,
     not in the plan file.

   If `knowledge/AI/` is empty or missing, say so plainly, suggest running `weekly-review` first,
   and ask whether to continue anyway. Do not read the digest or search the web for news here.

6. **Verify, don't discover.** Use WebSearch only to confirm a specific item you are about to
   recommend (date, availability, what it does) against the official source, and to check upcoming
   launches/events for the target week. Never invent a launch: if nothing is confirmed, write
   "nenhum confirmado".

7. **Build the plan.** Pick one topic per slot following the funnel stages. The same fields on
   all three days:
   - **Ângulo**: one line, specific (not "falar de agentes"). Always present, Monday included
   - **Sinal de demanda**: "em alta" or "sempre em alta". No numbers or quotes; link the pulse
     markdown if useful
   - **Já aconteceu**: links only, for what already happened. Omit when nothing did
   - **O que vai além**: what the author adds beyond what already exists
   - **Cuidado**: what to verify or watch out for, when there is something
   - **Extra**: prompt, template, image or video, if it would help. Say what it is at that
     point of the week (e.g. first version vs. adjusted after a test)
   - **Esforço**: baixo / médio / alto, so the author can organize the week

   Leave out: a provisional title (gancho), a "base" line, an explanation of the week's theme
   (just name it), "fora do plano" and discarded-candidate lists.

8. **Save and reply.** Write the plan to `content/ideas/plan-YYYY-MM-DD.md` (Monday's date;
   that folder is gitignored, keep it that way). Reply in Portuguese with the plan in the
   format below. End by offering to send the chosen topics to `/idea` or `/outline`; don't do it
   unprompted.

## Output format

```
## Semana de DD/MM a DD/MM

**Tema da semana:** <just the theme>
**Lançamentos e eventos:** <list with dates and sources; omit if nothing confirmed>

### Segunda (DD/MM) · Topo
**Ângulo:** ...
- Sinal de demanda: ...
- Já aconteceu: <links>
- O que vai além: ...
- Cuidado: ...
- Extra: ...
- Esforço: ...

### Quarta (DD/MM) · Meio
**Ângulo:** ...
- (same fields)

### Sexta (DD/MM) · Fundo
**Ângulo:** ...
- (same fields; add "Depende de:" when it needs a test)

### Reservas
- <2-3 backup ideas, only if worth keeping>

### Pendências de posts anteriores
- <promise made and not yet delivered>

### Sugestão de organização
<which post to write first/batch, what to produce in advance, whether there is a post in reserve>
```

Omit empty sections.

## Rules

- Never write outlines or prose; never touch `content/drafts/` or `content/posts/`; never use git.
- Every launch or trend claim needs a source (the evidence recorded in the assunto, or an official
  link). If unsure, say so.
- Respect `knowledge/lente-editorial.md`. No filler generalities. "Action" is not a command:
  clarity that changes how people work with agents counts.
- Never write to `knowledge/AI/` from here; that is `weekly-review`'s job, in dialogue with the author.
- Be opinionated: one recommended topic per slot, not a menu. Alternatives go in "Reservas".
- If the user gives constraints (travel, little time, a theme they want), plan around them
  and adjust effort accordingly.
