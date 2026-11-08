---
tags: [estudar, agents-production]
---
# Agent evals

Part of agent design. Prompt-level evals are in `evals-de-prompt.md`.

## Thesis (draft, from the author's reasoning on 2026-11-03)
- **Verifiability sets the automation ceiling.** Where a cheap, reliable labeler exists (tests, executable checks), output can be labeled without a human and the system can be highly automated. Where it does not, quality can still be good, but a human or a calibrated judge must label it, and that limits the automation level.
- **Measure precision and recall together.** Applies to detection tasks, where the agent flags items in a pile. Precision: of what it flagged, how much was real. Recall: of what was really there, how much it found (10 real, 5 of them flagged = 50%). Strict rules raise precision but drop real findings too, so recall falls; an agent that flags nothing has perfect precision and finds nothing. A verifier on each flag can raise precision only; recall needs a separate check (Shopify reintroduced known vulnerabilities). Which one to favor depends on the cost of a miss (GitHub: precision as main metric, recall as a safety floor).
- **LLM-as-a-judge is a cheaper, weaker labeler.** It is worse than a human, can be improved, and needs a small human-labeled sample to calibrate against.
- **Evaluate the trajectory, not only the final result.** The trajectory is what the agent did, not its hidden thinking: tool calls and arguments, tool results, intermediate outputs, final state. Written reasoning may not reflect what drove the output, so lean on what the agent did. Agents log it as a separate trace.
  - **Evals catch regressions.** A set of tests (labeled dataset) is rerun on every change to prompt, model or logic, to check that precision and recall did not drop. Each real failure found becomes a new test.
  - **Ladder to analyze traces, cheap to costly:** (1) code rules, cheap, fast, deterministic, catch structure (forbidden tool, skipped step); (2) LLM judge, only for what rules cannot decide, e.g. quality of reasoning or answer; (3) human, last resort, on a sample or on what the judge marks bad or unsure. Judge cost stays unless fewer traces reach it.
- **Context degradation is silent.** Output gets worse with no error and no known threshold, so context is always a candidate cause when quality is poor. Context is a subject of its own (see `specialist-vs-generalist.md`). Example: Shopify decides before the run, giving each agent a small, specific window. No strategy is proven best, so start small, iterate and try different approaches; human review of real traces is the fallback.

## Evidence
- **Shopify (R1).** Verifier agents write and run tests; a finding without a passing test is dropped. One audit's 30+ candidates were all downgraded or false positives after validation. Recall checked with reintroduced known vulnerabilities. Self-reported.
- **Google Cloud (R16).** An LLM judge failed 3 of 11 cases that the logs showed as passing. Live and plan-only runs evaluated side by side.
- **Brex (R20).** Static rules first, then an LLM judge on fewer than 3% of requests. Hacker News commenters called a probabilistic judge fragile.
- **PostHog (R5).** Review real traces before building evals.
- **Stripe (R14, R15) and Vercel (R10).** Human review stays where output cannot be verified automatically.
- **MMC (R24).** Startups begin with small, easy-to-verify tasks.

## Open
- Judge calibration: how large the human-labeled sample needs to be.
- Which trajectory elements a judge should see.

## Connections
- `agentes-em-producao.md`: source references.
- `specialist-vs-generalist.md`: context degradation and the context budget.
- `evals-de-prompt.md`: prompt-level evals and judge calibration.
