---
name: loopeng-plan-score
description: "Evaluate competing execution plans before an agent starts."
---

# Evaluate competing execution plans before an agent starts

1. Freeze the same goal, mandatory constraints and risk scenarios. Independently enumerate outputs and prerequisites before seeing candidate plans.
2. Score coverage, ordering, parallel safety and risk handling with concrete examples. Remove one prerequisite and add one conflicting write to check that the rubric catches both.
3. Return a comparison by dimension, disqualifying gaps and the smallest repair. Do not rank a plan that violates a required dependency above a valid one for speed.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 5, PDF pages 43–49.
