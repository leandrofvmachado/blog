# Hierarchical agents pattern

Part of agent design (see `arquitetura-de-agentes.md`).

## Thesis (draft, from the author's reasoning on 2026-11-05)
A hierarchy (a manager agent delegating to subagents) is probably a good idea only when **limited to one
level**. The problem is context handoff: every delegation passes context through an intermediary, and
subagents end up working with less context than they need. That hurts output quality.

There is also a **coordination cost**: more turns, so more cost, and lower quality when the subagents'
context is thin.

The "limit it to one level" part is the author's inference. No source below tests hierarchy depth
directly.

## Evidence
- **Microsoft, Azure SRE Agent (R11), full page read.** Self-reported. Went from 50+ subagents and 100+
  tools to a few generalists and 5 tools. "problems requiring more than four handoffs almost always
  failed." Failure modes: discovery, prompt fragility, agents bouncing the task back and forth, tunnel
  vision. "coordination is the real work."
- **PostHog (R5), full page read.** Self-reported. "A single loop beats subagents." Subagents still fit
  when the delegated tasks are "self-contained, and ideally independent."
- **Anthropic, multi-agent research system (13 Jun 2025), full page read.** Orchestrator-worker with a
  lead agent and parallel subagents, one level deep as far as the post says. Vague briefs led subagents to
  duplicate work and leave gaps; each needs "an objective, an output format, guidance on the tools and
  sources to use, and clear task boundaries." Subagents store results outside the conversation and pass
  back references, to avoid a "game of telephone." Not a fit for tasks that share context or have many
  dependencies. About 15x the tokens of a chat (internal figure). The 90.2% gain over a single agent is
  from an unpublished internal eval, with no sample size.
- **MAST, "Why Do Multi-Agent LLM Systems Fail?" (arXiv 2503.13657).** 1642 traces from 7 frameworks,
  benchmark tasks, not production. Failure shares: system design 44%, inter-agent misalignment 32%,
  verification 23%. Concludes failures come from "organizational design and agent coordination rather
  than the limitations of individual agents." No hierarchical-vs-flat comparison.
- **Anthropic PDF, Building Effective AI Agents.** Shows a hierarchical diagram (one marketing agent, four
  specialists) as an illustration only. No results given.

## Open
- No source compares hierarchy depth. A test on the author's own task would settle it.
- How to judge whether a subagent's context is good enough is still hard (outcome evals only; see
  `agent-evals.md`).

## Connections
- `agentes-em-producao.md`: R5, R11.
- `single-agent-pattern.md`: the baseline: one loop, where to start.
- `specialist-vs-generalist.md`: context as the deciding variable.
- `generator-evaluator-pattern.md` and `swarm-pattern.md`: the other agent design patterns.
- `parallel-workflow-pattern.md`: independent workers, no handoff between them.
- `sequential-workflow-pattern.md`: the other workflow pattern; evaluate each node by context and freedom.
- `arquitetura-de-agentes.md`: architecture choice.
