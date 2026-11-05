# Swarm (peer-to-peer) pattern

Part of agent design (see `arquitetura-de-agentes.md`). Side by side with `hierarchical-agents-pattern.md`, `sequential-workflow-pattern.md`, `parallel-workflow-pattern.md` and `generator-evaluator-pattern.md`.

## Thesis (draft, the assistant's reading of the sources, not yet confirmed by the author)
Peer agents with no fixed manager are the loosest design and the least documented. The evidence that
exists is anecdotal, and every working example adds structure around the agents: shared files, gates
where another agent checks the work, or a human. On the author's context-and-freedom view, a swarm gives
maximum freedom per node, so the context each peer receives has to be engineered carefully.

## Evidence
- **Anthropic PDF, Building Effective AI Agents (vendor guide, no results given).** Network or
  peer-to-peer: "many-to-many agent communication where any agent can communicate with any other agent
  directly". Cites "early benchmarking" that "swarm architecture slightly outperforms supervisor
  architecture across the board". Suggested for low-control work (research, brainstorming) where
  "unpredictability ... becomes a feature". The benchmark is not identified, so treat it with distrust
  (already flagged in `arquitetura-de-agentes.md`).
- **Google Cloud, agent teamwork (R18), full page read.** A hackathon experiment, not production: 10
  crews of 3 agents plus a coach. Agents "collaborate better through files than through messages"; the
  effective combination was messages that carry file paths. A coach at verification gates changed
  outcomes.
- **Frantzen, running the swarm (R22), introduction only.** One operator, self-reported, 4.5 months
  of an all-agent workforce. Failures: drift from the task, side jobs, falling output with healthy
  status reports, and rules that lost their reasons. Fixes were management-style: authorities and
  constraints encoded as hooks. A stop that did not cancel timers restarted the work.
  He sized the operation to "what I could read in a day".
- **Cursor, self-driving codebases (R25), first part only, research project.** Equal-role agents with a
  shared state file. The model "lost track of what it was doing", and "frequently stopped to proclaim
  success despite being far from it".
- **Microsoft, Azure SRE Agent (R11).** Failure modes in its 50+ agent design, including agents
  bouncing a task back and forth. This is about hierarchical routing, not a swarm, but the loop
  appears in peer-style handoffs too.

## Open
- No production report of a swarm with measured results in this set.
- Who or what stops a swarm: R22 shows that stopping is a real problem.

## Connections
- `agentes-em-producao.md`: R11, R18, R22, R25.
- `agentes-long-running.md`: R22 and state in files.
- `generator-evaluator-pattern.md`: gates where one agent checks another.
- `hierarchical-agents-pattern.md`, `sequential-workflow-pattern.md`, `parallel-workflow-pattern.md`: the other patterns.
- `arquitetura-de-agentes.md`: the PDF's swarm benchmark is flagged there as untrusted.
- `single-agent-pattern.md`: the baseline: one loop, where to start.
