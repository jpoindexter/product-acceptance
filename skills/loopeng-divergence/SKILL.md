---
name: loopeng-divergence
description: "Find where an iterative agent starts making its result worse."
---

# Find where an iterative agent starts making its result worse

1. Align successive outputs, independent quality readings, visible context and actions. Identify the best verified intermediate result and first decline.
2. Compare a frozen-input replay, a restored-context replay and an independent score. Distinguish stale evidence, objective mismatch and noisy feedback.
3. Return the first degrading change, a preservation rule for the best safe result and a retest. Never treat a lower error proxy alone as proof of improvement.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 3, PDF pages 22–28, 284.
