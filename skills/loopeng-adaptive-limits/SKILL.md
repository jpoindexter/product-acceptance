---
name: loopeng-adaptive-limits
description: "Calibrate adaptive agent step limits from observed completion data."
---

# Calibrate adaptive agent step limits from observed completion data

1. Separate verified completions, premature stops and runaway cases. Estimate a step allowance per task class from measured completion tails and an explicit safety margin. Count verified successes separately from right-censored runs that hit their old limit.
2. Compare a fixed allowance with a bounded low-cost difficulty probe. Shorten when success is verified and reallocate only unused allowance when progress is real. Test wrong classification and a slow call.
3. Return limits, early-exit proof, censored cases and worst-case spend. Never extend the authorized hard cap or classify exhaustion as success.

See the [worked cases](../../references/loop-examples.md) for a concrete exercise.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix B, PDF pages 10–12, 34–40, 284–286.
