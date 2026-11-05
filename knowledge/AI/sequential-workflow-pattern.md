# Sequential workflow pattern

Part of agent design (see `arquitetura-de-agentes.md`). Side by side with `hierarchical-agents-pattern.md`.

## Thesis (draft, from the author's reasoning on 2026-11-05)
Almost every task has a known high-level order (cooking: get ingredients, chop, heat or chill, assemble,
eat). So a sequential skeleton is usually available. The question is not "workflow or agent" for the whole
task. It is how much **freedom** each step needs. Steps that are well defined can be fixed. Steps that are
unstructured should be agents with 1) freedom and 2) good context.

**Evaluate every node by context and freedom:**
- **Freedom:** how tightly should this step be controlled? Fixed code, a constrained agent, or a free
  agent loop?
- **Context:** does this step receive what it needs from the steps before it? A free step with thin
  context works blind (same handoff problem as in `hierarchical-agents-pattern.md`).

A coding step may deliver weak output to the next step, so a fixed chain needs a check between steps.

## Why the sources send different signals (hypotheses, the assistant's, not confirmed)
1. Openness is per step, not per task. The signals differ because they judge different steps.
2. Different reason for control: audit and proof the process was followed (Anthropic PDF) vs output
   quality (PostHog).
3. What sits inside the node: one LLM call per node can't self-correct; a skeleton whose nodes are agent
   loops can (Stripe).
4. Source type: vendor guide with no results vs first-hand reports from one product each.
5. Timing: PostHog wrote in Nov 2025; Cursor says the harness shrinks as models improve (R8).

## Evidence
- **Anthropic PDF, Building Effective AI Agents (no publication date; file created 2 Dec 2025).** Vendor
  guide, no results given. Workflows are "predefined and static"; sequential and hierarchical are its two
  common workflow patterns. Sequential: "predetermined control flow with defined execution paths",
  "clear audit trails and deterministic behavior", suited to regulatory settings. Cost: "comes at the
  cost of flexibility when handling edge cases or novel scenarios". Use when tasks "can be cleanly
  decomposed into fixed subtasks"; the goal is to trade latency for accuracy by making each AI call
  "an easier, more focused task". Avoid for "only a few stages that a single agent can accomplish
  effectively", when agents "need to collaborate rather than hand off work", or when the workflow
  "requires backtracking or iteration". Routing inside it can be code or a model.
- **PostHog (R5), full page read.** Self-reported. Moved to LangChain + LangGraph, and says they
  wouldn't today. "graphs are a terrible way of orchestrating free-form work. In a graph, the LLM can't
  self-correct and context is all too easily lost."
- **Stripe, Minions part 2 (R15), full page read.** Self-reported. "Blueprints": workflows in code where a
  node runs either deterministic code or an agent loop. Linters and push don't call an LLM. "putting LLMs
  into contained boxes" for reliability and fewer tokens. At most two CI rounds.
- **Microsoft, Azure SRE Agent (R11), full page read.** Self-reported. "We hadn't built an agent - we'd
  built a workflow with an LLM stapled on." Moved to a few generalists and 5 tools.

## Open
- No source compares fixed sequences against free agents on the same task.
- Best way to pass context between steps: files (R3, R4, R18) vs summaries. Not tested here.

## Connections
- `agentes-em-producao.md`: R5, R11, R15.
- `hierarchical-agents-pattern.md`: same context-handoff problem.
- `generator-evaluator-pattern.md` and `swarm-pattern.md`: the other agent design patterns.
- `parallel-workflow-pattern.md`: the other workflow pattern.
- `single-agent-pattern.md`: the baseline: one loop, where to start.
- `specialist-vs-generalist.md`: context as the deciding variable.
- `arquitetura-de-agentes.md`: open question "workflow in code or single agent?".
