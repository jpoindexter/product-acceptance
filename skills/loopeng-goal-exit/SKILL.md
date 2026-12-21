---
name: loopeng-goal-exit
description: "Stop a loop immediately after verified success. Apply this for Loop Engineering pattern 2. Bind the completion predicate to a durable result."
---

# Stop a loop immediately after verified success

1. Bind the completion predicate to a durable result.
2. Check it before scheduling each action and after every observation. Distinguish cancellation of queued work from reconciliation of effects already in flight.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

Use the [local steps calculator](../../references/calculators.md#steps) on an approved fixture. Check the input assumptions before interpreting its result.

## Worked check

A receipt arrives before a queued retry. Return that receipt once and suppress the retry. A promise to finish must leave the goal open.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 284.
