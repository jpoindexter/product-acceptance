---
name: loopeng-prefetch-value
description: "Measure speculative reads and wasted work. Apply this for Loop Engineering pattern 87. List eligible reads and trigger predictions."
---

# Measure speculative reads and wasted work

1. List eligible reads and trigger predictions.
2. Compare demand-only and prefetch runs on identical request sequences. Count useful hits, discarded reads, latency and incremental cost.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A user switches projects before the response arrives. Drop the old read and count it as waste even if the next view loads quickly.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 297.
