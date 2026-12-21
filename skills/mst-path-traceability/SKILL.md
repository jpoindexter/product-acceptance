---
name: mst-path-traceability
description: "Link a requirement to a transition sequence. Express the obligation as a start condition, ordered edge IDs and an observable consequence."
---

# Link a requirement to a transition sequence

1. Express the obligation as a start condition, ordered edge IDs and an observable consequence.
2. Map the shortest satisfying path and a near miss. Require one continuous witnessed execution.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

A grant and revocation appear in different runs. Keep the revoke-after-grant requirement open until the same subject experiences both in order.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 2, PDF pages 86–91.
