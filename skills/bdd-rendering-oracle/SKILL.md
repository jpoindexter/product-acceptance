---
name: bdd-rendering-oracle
description: "Separate screen formatting errors from incorrect business values. Start with a known domain value and explicit display rules."
---

# Separate screen formatting errors from incorrect business values

1. Start with a known domain value and explicit display rules.
2. Capture the underlying value and the visible representation under each relevant locale. Compare the two independently.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A 1250-cent total is stored correctly but rendered as 1250 dollars. Return the display defect with the original units and a zero-value control.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 10, PDF pages 289–291.
