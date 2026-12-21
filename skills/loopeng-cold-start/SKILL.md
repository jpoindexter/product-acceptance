---
name: loopeng-cold-start
description: "Evaluate prewarming against cold starts. Apply this for Loop Engineering pattern 90. Define the idle interval and first usable result."
---

# Evaluate prewarming against cold starts

1. Define the idle interval and first usable result.
2. Compare cold and prewarmed fixture runs including initialization failures, memory pressure and idle cost.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A warm request is faster but the first request after eviction still stalls. Report both distributions and the fraction of traffic benefiting.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 297.
