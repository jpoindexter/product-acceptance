---
name: mst-closed-corner
description: "Construct a six-case closed boundary intersection. Take the joint equality point and a joint interior."
---

# Construct a six-case closed boundary intersection

1. Take the joint equality point and a joint interior.
2. Violate each inclusive bound alone by one increment and by a larger amount, keeping its partner valid. Record the original outcome on all six.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

For x at most 5 and y at least 2 use (5,2), (3,4), (6,2), (9,4), (5,1) and (3,0). Only the first two qualify.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 3, PDF pages 156–160.
