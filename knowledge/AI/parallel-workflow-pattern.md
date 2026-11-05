# Parallel workflow pattern

Part of agent design (see `arquitetura-de-agentes.md`). Side by side with `sequential-workflow-pattern.md` and `hierarchical-agents-pattern.md`.

## Thesis (draft, from the author's reasoning on 2026-11-05)
Running independent work in parallel is a very good way to accelerate work. It fits because the tasks
are independent, so there is no handoff between them and the context-handoff problem of hierarchy does
not appear. Evaluate every node by context and freedom (see `sequential-workflow-pattern.md`): each
parallel worker needs a complete brief, since it can't ask the others.

## Evidence
- **PostHog (R5), full page read.** Self-reported. Subagents "still have their place" when you want to
  parallelize work. "What's important is that the delegated tasks are self-contained, and ideally
  independent."
- **Shopify, agentic harness (R1), full page read.** Self-reported. Hunters run in parallel per code
  partition. Verifiers run sequentially because "tests are the oracle; sequential execution avoids port,
  database, and fixture collisions", on a different model than the hunters.
- **Anthropic, multi-agent research system (13 Jun 2025), full page read.** The lead agent spins up 3-5
  subagents in parallel, and says this cut research time by up to 90% for complex queries. Works best for
  breadth-first work, with the cost of about 15x the tokens of a chat (internal figure). Not a fit when
  agents must share context or have many dependencies.
- **Anthropic PDF, Building Effective AI Agents (vendor guide, no results given).** Parallel workflows
  "distribute independent tasks across multiple agents simultaneously"; agents "operate independently
  without handing off results to each other." Two variants: sectioning (different parts of a task) and
  voting (the same task several times, for confidence). Use for speed or multiple perspectives. Example: a
  loan risk assessment with credit, market, operational and regulatory agents plus an aggregator.

## Open
- Cost: parallel multiplies token use. When it pays is untested here.
- Merging results: the aggregator step is where context could be lost again. Not covered by these sources.

## Connections
- `agentes-em-producao.md`: R1, R5.
- `sequential-workflow-pattern.md` and `hierarchical-agents-pattern.md`: the other patterns.
- `generator-evaluator-pattern.md` and `swarm-pattern.md`: the other agent design patterns.
- `single-agent-pattern.md`: the baseline: one loop, where to start.
- `specialist-vs-generalist.md`: Shopify's specialist hunters.
- `arquitetura-de-agentes.md`: the PDF's open items on sectioning and voting.
