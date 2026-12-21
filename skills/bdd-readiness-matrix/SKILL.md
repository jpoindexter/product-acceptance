---
name: bdd-readiness-matrix
description: "Reconcile feature readiness with requirement coverage. Join the full requirement list to examples and candidate-specific outcomes."
---

# Reconcile feature readiness with requirement coverage

1. Join the full requirement list to examples and candidate-specific outcomes.
2. Calculate coverage using all in-scope requirements and readiness using features with every required outcome verified. Keep missing and pending distinct.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

Use the [local readiness calculator](../../references/calculators.md#readiness) on an approved fixture. Check the input assumptions before interpreting its result.

## Worked check

One feature has two specified rules and one pending test. Report two of two specified and zero of one ready.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 16, PDF pages 458–463.
