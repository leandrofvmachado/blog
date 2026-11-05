# Generator-evaluator pattern

Part of agent design (see `arquitetura-de-agentes.md`). Side by side with `hierarchical-agents-pattern.md`, `sequential-workflow-pattern.md` and `parallel-workflow-pattern.md`.

## Thesis (draft, the assistant's reading of the sources, not yet confirmed by the author)
One agent produces, another checks it, and the checker is independent of the producer. It works when
there are clear criteria for "good" and the check can be grounded in something real (tests, a different
model, a human). It is the same node question as elsewhere: evaluate the evaluator by context and
freedom. An evaluator that sees only the final answer, or that has no real way to check, adds cost
without catching much.

## Evidence
- **Shopify, agentic harness (R1), full page read.** Self-reported. Verifiers run after the hunters, on
  a different model than the hunters. "Tests are the oracle": a verifier writes and runs tests against
  each candidate finding. In one audit a model found 30+ candidate vulnerabilities and, after
  validation, every one was a false positive or downgraded.
- **Anthropic, harness design (R2), partial read (first part only).** A three-agent design: planner,
  generator and evaluator, for multi-hour coding sessions. The evaluator design and results were not
  read.
- **Google Cloud, eval lessons (R16), full page read.** Self-reported, one plugin, 11 prompts. The
  automated grader marked 3 prompts as failing, but the raw tool-call logs showed the plugin had
  passed. "Don't grade an agent on its closing pitch. Score the raw execution trajectory."
- **Google Cloud, agent teamwork (R18), hackathon experiment, not production.** A "film" reported as
  finished was a 94-byte placeholder. A coach role at verification gates changed outcomes, with each
  step checked by at least one other agent.
- **Brex, CrabTrap (R20), full page read plus HN thread.** An LLM judge as an HTTP proxy that checks
  agent requests (static rules first, judge on under 3% of requests). Commenters on HN said a
  probabilistic judge is fragile.
- **Anthropic PDF, Building Effective AI Agents (vendor guide, no results given).**
  "Evaluator-optimizer": a generator and an evaluator in iterative cycles until quality standards are
  met, with "higher token costs". Use when "clear evaluation criteria exist" and refinement has
  "demonstrable value". Avoid when first-attempt quality is enough, when criteria are subjective or
  unclear, when evaluators "lack domain expertise", in real-time use, or under strict token budgets.

## Open
- No source measures how often the evaluator is wrong against how often it catches real errors.
- How much context the evaluator should get (the output only, or the whole trajectory) is only
  addressed by R16.

## Connections
- `agentes-em-producao.md`: R1, R2, R16, R18, R20.
- `agent-evals.md`: evaluating agents.
- `evals-de-prompt.md`: prompt-level evals.
- `parallel-workflow-pattern.md`: Shopify's hunters and verifiers combine parallel and generator-evaluator.
- `sequential-workflow-pattern.md`, `hierarchical-agents-pattern.md`, `swarm-pattern.md`: the other patterns.
- `arquitetura-de-agentes.md`: lists evaluator-optimizer as a gap to incorporate.
- `single-agent-pattern.md`: the baseline: one loop, where to start.
