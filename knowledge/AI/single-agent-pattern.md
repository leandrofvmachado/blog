# Single agent pattern

Part of agent design (see `arquitetura-de-agentes.md`). Side by side with `hierarchical-agents-pattern.md`, `sequential-workflow-pattern.md`, `parallel-workflow-pattern.md`, `generator-evaluator-pattern.md` and `swarm-pattern.md`.

## Thesis (draft, from the author's reasoning on 2026-11-05)
A single agent loop is very strong, and it is where to start. Three reasons:
1. **Context.** It is much easier to manage the context of one agent than of several.
2. **Simpler to improve.** One loop, one trace to read, one prompt to change.
3. **Trust in the model.** Models are good enough that trusting them tends to help.

Limit (from the sources): one context can still fill up, and reason 3 holds only when the task fits in
one window. When it doesn't, split, as in `specialist-vs-generalist.md`.

## Evidence
- **Context (1).**
  - Microsoft, Azure SRE Agent (R11): collapsed dozens of specialists into a few generalists, with domain
    knowledge moved "into files the agents could read on demand". "The agent got more reliable, not less."
  - PostHog (R5): "A single loop beats subagents"; in a graph "context is all too easily lost."
  - Limit: Shopify (R1) saw a generalist fill its window chasing "potential" findings, and Anthropic (R2)
    describes "context anxiety" as the window fills.
- **Simpler to improve (2).**
  - Anthropic, multi-agent research system (13 Jun 2025): "small changes to the lead agent can
    unpredictably change how subagents behave", and "errors compound".
  - PostHog (R5): a weekly session reading real production traces, and "to-dos are a super-power" via a
    todo tool that does nothing.
  - Vercel (R9): one bash tool took an SQL agent from 80% to 100% on five queries, on top of a good
    semantic layer. Self-reported, tiny sample.
- **Trust in the model (3).**
  - Cursor (R8): the harness shrinks as the model improves.
  - PostHog (R5): its step changes came from model releases.
  - Limit: Shopify's generalist produced noise with a strong model (R1), and R23 (HumanLayer) reports
    failures of a fully hands-off setup.
- **Cost.** Anthropic's research post: about 4x the tokens of a chat for an agent, about 15x for
  multi-agent (internal figures, no method published).
- **Anthropic PDF, Building Effective AI Agents (vendor guide).** Start with single agents for high
  control, and "if the work involves straightforward, repeatable tasks, a single well-designed agent is
  likely sufficient". Also says to test a single agent with skills before going multi-agent
  (`arquitetura-de-agentes.md`).

## Open
- No source says when a single agent stops being enough, other than the context filling up.
- Reason 3 is the author's; the sources support it only indirectly (Cursor, PostHog).

## Connections
- `agentes-em-producao.md`: R1, R2, R5, R8, R9, R11, R23.
- `agentic-where-to-start.md`: start with a single agent loop.
- `specialist-vs-generalist.md`: when the context forces a split.
- `hierarchical-agents-pattern.md`, `sequential-workflow-pattern.md`, `parallel-workflow-pattern.md`, `generator-evaluator-pattern.md`, `swarm-pattern.md`: the other patterns.
- `arquitetura-de-agentes.md`: lists single agent as an option for high control.
