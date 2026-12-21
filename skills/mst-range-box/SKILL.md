---
name: mst-range-box
description: "Probe multidimensional intervals without enumerating every corner."
---

# Probe multidimensional intervals without enumerating every corner

1. Confirm independent dimensions, meaningful precision and distinct lower and upper accepted endpoints per dimension.
2. Use the all-low and all-high accepted corners. Each corner also supplies a passing value away from the opposite border when the interval is wide enough. For each dimension go just outside and farther outside each end while all other dimensions stay valid.
3. Return the 4n + 2 candidate rows for n ordinary dimensions and any infeasible or duplicate points. For coupled constraints or singleton intervals document the exception and redesign.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 167–168.
