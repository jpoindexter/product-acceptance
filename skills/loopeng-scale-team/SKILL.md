---
name: loopeng-scale-team
description: "Stress-test agent pools and hierarchical delegation."
---

# Stress-test agent pools and hierarchical delegation

1. Estimate queue arrival rate, service time, worker limits and per-job cost. Define a unique task owner, maximum delegation depth and shared resource ceiling.
2. Model a burst, a slow worker, a crash and a scale-down with pending work. Check leases, cancellation propagation, partial aggregation and cleanup of idle workers.
3. Return a capacity plan with queue delay, duplicate ownership, orphaned jobs and cost per completion. Identify the first bottleneck before increasing concurrency.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 7, PDF pages 74–77, 292–293.
