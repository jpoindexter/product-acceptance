---
name: bdd-change-rule
description: "Update living specifications safely when a business rule changes."
---

# Update living specifications safely

1. Find the old rule in examples, tests and reports and recover its previous motivation.
2. Separate deliberately changed outcomes from invariants. Introduce the new case before changing implementation and retain a neighboring regression.
3. Return the supersession map with original evidence, new candidate results and documents still describing old behavior.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 2.3.9, 3.7. PDF pages 58–59, 98–103.
