---
name: mst-equality-probes
description: "Test equality, inequality and Boolean decisions where ordinary four-point selection does not apply."
---

# Test equality, inequality and Boolean decisions where ordinary four-point selection does not apply

1. Determine whether the rule accepts exactly one value, excludes one value or tests a Boolean flag. Confirm representation and normalization.
2. For equality and inequality choose the target plus a feasible value strictly on each side. For a Boolean use both values. Treat absent or unknown values separately when supported.
3. Return the truth pattern and expected side effects. Include a nearby alternative operator the cases would expose and any unreachable side.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 152–154.
