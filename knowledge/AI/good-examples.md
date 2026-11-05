# Good examples

Reference documents worth keeping. One short summary and a link each.

## Shopify, "Building an agentic harness that outlasts the model"
[Link](https://shopify.engineering/building-an-agentic-harness-that-outlasts-the-model) · Zack Deveau, 2026-07-29 · first-hand, self-reported numbers

Shopify's AppSec team runs a multi-agent pipeline (Dispatch) that finds vulnerabilities in their Rails
apps, proves them with real tests, and opens draft PRs with fixes. Stages: test bootstrap, architecture
docs, file cataloging, partitioning, parallel category-specific hunters, sequential verifiers on a
different model, post-processing, reporting, remediation.

Main lessons:
- **Tests are the oracle.** A finding counts only if a real integration test proves it. Strict per-category rules define "proven". One model found 30+ candidates; every one was downgraded or a false positive after validation.
- **Specialize to protect context.** A generalist with no vulnerability type filled its window with "potential" issues and produced noise. Category-specific hunters with encoded security and company context worked. The generalist stays as a gap-filler with extra scrutiny.
- **Partition the code.** Chunks of 20-30% of the model's window, with a shared architecture doc, gave better accuracy and recall.
- **Deterministic code where possible.** Scripts own credentials, Git, storage and output structure.
- **The harness outlasts the model.** Better models find more candidates and more confident noise; the durable advantage is the test oracle, partitioning and cross-model verification.

Results: 80+ apps scanned, 300+ findings in about six weeks, $50-$300 per full scan, $5-$50 per diff scan.

Used in: `specialist-vs-generalist.md`.
