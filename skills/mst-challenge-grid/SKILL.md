---
name: mst-challenge-grid
description: "Look for blind spots in a large Cartesian product of nearby boundary values."
---

# Look for blind spots in a large Cartesian product of nearby boundary values

1. Extract the individual values used in the grid and identify which branch outcomes each can reach.
2. Construct a plausible wrong operator or missing subcase consistent with the sampled rows. Seek an interior or exterior witness that separates it from the correct rule while the other predicates permit observation.
3. Return the smallest counterexample and the missing domain obligation. If no witness is found, record the search limits instead of certifying the grid.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 216–219.
