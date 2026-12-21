---
name: loopeng-calibration-probe
description: "Test whether a warmup probe improves allocation. Apply this for Loop Engineering pattern 13. Cap a read-only probe, log its predicted effort and count its cost against the same budget."
---

# Test whether a warmup probe improves allocation

1. Cap a read-only probe, log its predicted effort and count its cost against the same budget.
2. Pair each task with a run using the default allocation.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

An easy item takes one call either way. Charge the extra probe and report how often it changes decisions, total spend and completion by difficulty.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 285.
