---
name: loopeng-compute-timing
description: "Choose lazy loading, prefetch or deferred computation for agent work."
---

# Choose lazy loading, prefetch or deferred computation for agent work

1. Measure branch frequency, data sensitivity, wait time, freshness requirement and whether a partial result is useful.
2. Compare on-demand reads with bounded prefetch for likely authorized inputs. Queue deferrable work with a job ID. Test an abandoned branch, stale prefetched data and a failed background task.
3. Return time to useful output, wasted work, cost and final delivery evidence. Never prefetch restricted data or perform speculative writes.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix B, PDF pages 275–276, 296–297.
