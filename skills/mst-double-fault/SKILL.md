---
name: mst-double-fault
description: "Test the test designer’s boundary assumption. Derive expected outcomes separately from the generated points."
---

# Test the test designer’s boundary assumption

1. Derive expected outcomes separately from the generated points.
2. Vary the designer’s operator and implementation operator independently and find a surviving wrong pair. Keep the requirement as the oracle.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

A policy includes 20 but both implementations exclude it. Recompute the expected result at 20 from the policy and add the missed witness even if both tools agree.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 3, PDF pages 198–199.
