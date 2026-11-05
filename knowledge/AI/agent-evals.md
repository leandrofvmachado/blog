---
tags: [estudar, agents-production]
---
# Agent evals

Part of agent design. Prompt-level evals are in `evals-de-prompt.md`.

## Thesis (draft, from the author's reasoning on 2026-11-03)
- **Verifiability sets the automation ceiling.** Where a cheap, reliable labeler exists (tests, executable checks), output can be labeled without a human and the system can be highly automated. Where it does not, quality can still be good, but a human or a calibrated judge must label it, and that limits the automation level.
- **Measure precision and recall together.** A falling false-positive count alone can mean the agent reports less. Shopify measured recall by reintroducing known vulnerabilities and checking whether the scan found them.
- **LLM-as-a-judge is a cheaper, weaker labeler.** It is worse than a human, can be improved, and needs a small human-labeled sample to calibrate against.
- **Evaluate the trajectory, not only the final result.** The judge should see the actions, tool calls and intermediate results that led to the output. Written reasoning may not reflect what drove the output, so lean on what the agent did.
- **Context degradation is silent.** Output gets worse with no error and no known threshold. The sources handle it by design (context budget per agent, resets with structured handoff, executable verifiers), with human review of real traces as the fallback.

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
