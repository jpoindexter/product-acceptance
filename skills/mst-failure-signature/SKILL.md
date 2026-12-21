---
name: mst-failure-signature
description: "Preserve the correct failure when reducing an input. Define the symptom, observation window and execution phase."
---

# Preserve the correct failure when reducing an input

1. Define the symptom, observation window and execution phase.
2. Alternate a known-good minimal control with reductions of the original failure. Reject reductions that replace the symptom with an earlier unrelated error.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

A queued test never starts. A malformed file that fails immediately is a different result. Keep the smallest valid case that remains queued.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 4, PDF pages 226–232.
