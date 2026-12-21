---
name: bdd-table-scope
description: "Choose between one data table and independent outline cases. Determine whether rows participate in one transaction or represent separate experiments."
---

# Choose between one data table and independent outline cases

1. Determine whether rows participate in one transaction or represent separate experiments.
2. For a single operation preserve all rows together. For independent cases expand each with fresh setup and its own expected result.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

Two items qualify only together for a discount. Require one cart with both lines. Exercise different discount thresholds as separate carts.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 7, PDF pages 202–206.
