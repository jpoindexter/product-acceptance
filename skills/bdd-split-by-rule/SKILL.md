---
name: bdd-split-by-rule
description: "Plan incremental automation of a large journey by business rule."
---

# Plan incremental automation of a large journey by business rule

1. List the independent consequences of each workflow branch. Identify which rule would change each consequence.
2. Group positive and contrasting scenarios under one rule at a time. Order batches by risk, keeping prerequisites explicit and sharing setup without linking test execution.
3. Return batches with a demonstrable result and outstanding branches for each rule.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 14.1.5, 14.1.6. PDF pages 402–409.
