---
name: mst-or-complement
description: "Design independent witnesses for disjunctive predicates. Complement each disjunct and join the complements with AND."
---

# Design independent witnesses for disjunctive predicates

1. Complement each disjunct and join the complements with AND.
2. Preserve strictness when negating. Vary one condition while the remaining original disjuncts are false and rescore under the original expression.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

For x below 3 or y above 7, (3,7) fails. Both (2,7) and (3,8) pass for different reasons. Tag the responsible clause for each.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 3, PDF pages 162–166.
