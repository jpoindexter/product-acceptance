---
name: mst-open-corner
description: "Test the intersection of two strict inequalities. Move both coordinates inward by their own increments."
---

# Test the intersection of two strict inequalities

1. Move both coordinates inward by their own increments.
2. Hold one inside while the other hits equality, then repeat with roles swapped. Add a joint interior and a far failure per axis.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

For integer x below 5 and y above 2, start at (4,3). Test (5,3), (4,2), (2,5), (8,5) and (2,0). The double equality alone cannot isolate either defect.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 3, PDF pages 161–163.
