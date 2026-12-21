---
name: mst-paired-reversal
description: "Test reversal of a compound edit. Model a move as linked removal and insertion effects with shared identity."
---

# Test reversal of a compound edit

1. Model a move as linked removal and insertion effects with shared identity.
2. Exercise accept and reject from both ends of the change and compare the resulting content to the original and intended versions.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

Reject the insertion half of a tracked move. Check whether the original returns exactly once and whether either half remains pending.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 2, PDF pages 126–129.
