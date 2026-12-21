---
name: loopeng-canary
description: "Plan an agent canary with measurable rollback criteria."
---

# Plan an agent canary with measurable rollback criteria

1. Define eligible cohorts, baseline and candidate versions, independent outcome metrics, observation window and unacceptable effects.
2. Assign stable comparison groups and simulate a quality drop, delayed metric, low sample and a critical violation. Verify the proposed rollback preserves pending work and known effects.
3. Return a staged decision table, hold conditions and rollback owner. Never treat missing telemetry as success or route real traffic from the plan.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix B, PDF pages 107–109, 239–244, 295.
