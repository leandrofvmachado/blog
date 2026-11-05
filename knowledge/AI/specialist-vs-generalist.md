# Specialist vs generalist agents

Part of agent design (see `arquitetura-de-agentes.md`).

## Thesis (draft, from the author's reasoning on 2026-11-03)
The deciding variable is context. Output quality degrades as the context window fills. A task that
will push the context past that point should be split into narrow specialists, each with a verifier.
A task that fits comfortably in one window, inside an environment that already bounds it, should stay
with one generalist.

## Evidence
- **Shopify, agentic harness (R1), full page read.** Self-reported.
  - Generalist failure: a "security generalist" multi-agent setup produced many "potential" or
    "theoretical" issues, wrong or theoretical fixes, and non-deterministic results. "Without a clear
    vulnerability type, models would often fill up their context windows chasing an unordered list of
    'potential' findings and either give up on the task or be forced into compaction."
  - Specialists are not only a narrowed task. Hunters are category-specific and carry "multiple layers
    of software security and Shopify-context encoded to guide their search". Verifiers carry strict
    rules for what counts as a proven finding (e.g. the IDOR verifier: fixtures from two tenants,
    full-stack tests, cross-tenant data extracted).
  - Context is managed on purpose. Code is split into partitions of roughly 20-30% of the model's
    window, leaving room for exploration and tool use. A shared architecture document is produced once
    and reused, so hunters keep most of their window for the task. Against reintroduced known
    vulnerabilities, partitioned runs had better accuracy and recall than non-partitioned runs.
  - The generalist is not dropped. With rigorous encoded principles it fills gaps left by the category
    agents, but its results need extra scrutiny (lower accuracy and recall).
  - Cost tradeoff: one agent over the whole repo is cheapest and loses accuracy and recall; a full
    pipeline per file is the most expensive.
- **Anthropic, harness design (R2).** Models lose coherence as the context fills and may wrap up early
  ("context anxiety").
- **Vercel, SQL agent (R9).** One bash tool beat many specialized tools, on top of a good semantic layer.
  The environment bounded the task, so splitting was unnecessary.

## Connections
- `agentes-em-producao.md`: source references R1, R2, R9.
- `agentes-long-running.md`: context reset vs compaction.
- `good-examples.md`: Shopify harness summary and link.
