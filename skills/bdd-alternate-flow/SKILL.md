---
name: bdd-alternate-flow
description: "Recover the join point of an alternate journey. Number the baseline actions."
---

# Recover the join point of an alternate journey

1. Number the baseline actions.
2. Mark the first divergence, changed state, recovery step and earliest valid point of re-entry. Give terminal alternatives their own consequence.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A payment challenge returns to checkout. Resume at receipt only after an authorization exists. A cancelled challenge must leave the order unpaid.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 6, PDF pages 182–186.
