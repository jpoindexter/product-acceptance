---
name: mst-mutant-equivalence
description: "Separate equivalent changes from inadequate tests. Compare each surviving mutation with the original over the declared domain."
---

# Separate equivalent changes from inadequate tests

1. Compare each surviving mutation with the original over the declared domain.
2. Look for an input where their decisions differ. Distinguish proven equivalence on a bounded domain from unresolved survival.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

For integer counts, x greater than 4 and x at least 5 agree. Introduce half units and show the separating input 4.5 before reusing the classification.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 1, PDF pages 42–45.
