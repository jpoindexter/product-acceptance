---
name: mst-loop-order
description: "Test whether self-loop ordering changes exit behavior. For a state with multiple self-loops choose one exit."
---

# Test whether self-loop ordering changes exit behavior

1. For a state with multiple self-loops choose one exit.
2. Hold the entry prefix and data fixed while swapping feasible loop orders. Compare exit values as well as state identity.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

Use the [local transitions calculator](../../references/calculators.md#transitions) on an approved fixture. Check the input assumptions before interpreting its result.

## Worked check

Changing currency then applying credit gives a different total from the reverse order. Record both histories and establish whether order is a required distinction.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 2, PDF pages 112–114.
