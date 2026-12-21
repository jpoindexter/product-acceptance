---
name: mst-mixed-corner
description: "Test one open and one closed endpoint together. Construct a satisfying corner by moving only the strict coordinate inward."
---

# Test one open and one closed endpoint together

1. Construct a satisfying corner by moving only the strict coordinate inward.
2. Make one near failure per axis, then one joint interior and two isolated far failures. Check each equality separately.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

For x below 5 and y at least 2, (4,2) passes, (5,2) and (4,1) fail. Add (2,4), (8,4) and (2,0) to cover the distant cases.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 3, PDF pages 160–161.
