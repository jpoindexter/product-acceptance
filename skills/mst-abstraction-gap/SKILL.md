---
name: mst-abstraction-gap
description: "Audit abstract paths for missing concrete test data. For each generated step list its input domain, prior state, expected response and unresolved choices."
---

# Audit abstract paths for missing concrete test data

1. For each generated step list its input domain, prior state, expected response and unresolved choices.
2. Attempt two concrete instantiations with different state consequences. Split the abstract step if needed.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

Adding an item may leave the basket below a threshold or cross it. Produce separate concrete paths and identify the first diverging response.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 2, PDF pages 63–73.
