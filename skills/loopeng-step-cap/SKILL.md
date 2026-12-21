---
name: loopeng-step-cap
description: "Test a hard iteration ceiling across retries. Apply this for Loop Engineering pattern 1. Define what consumes a step and persist a per-run counter before dispatch."
---

# Test a hard iteration ceiling across retries

1. Define what consumes a step and persist a per-run counter before dispatch.
2. Replay an unfinished job at the last two positions and again after restart.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

Use the [local steps calculator](../../references/calculators.md#steps) on an approved fixture. Check the input assumptions before interpreting its result.

## Worked check

With a cap of three, a failed third call still consumes its slot. Require a stopped receipt with unfinished work and no fourth dispatch.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 284.
