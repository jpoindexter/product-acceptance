---
name: loopeng-pool-warmup
description: "Measure resource pooling and cold-start mitigation for agent workers."
---

# Measure resource pooling and cold-start mitigation for agent workers

1. Record first-request and steady-state timing for connection, model initialization and execution. Define idle cost and isolation requirements.
2. Compare cold, pooled and prewarmed starts under a burst. Simulate an expired connection and check that one user's state never leaks to the next.
3. Return tail latency, idle cost, saturation point and invalidation behavior. Justify prewarming against expected traffic and available budget.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix B, PDF pages 275–276, 297.
