---
name: loopeng-runtime-migration
description: "Plan a migration from an agent framework to a custom runner."
---

# Plan a migration from an agent framework to a custom runner

1. Record the constraint driving migration, existing contracts and a baseline suite spanning outputs, state, errors and costs.
2. Compare incremental replacement, a compatibility adapter and parallel evaluation. Replay the same cases with external effects stubbed. Test interrupted jobs and rollback across versions.
3. Return a cutover decision, parity gaps and a restoration plan. Avoid dual execution of live effects and require a separate release decision.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix C, PDF pages 16–20, 300–304.
