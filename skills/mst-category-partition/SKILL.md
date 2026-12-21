---
name: mst-category-partition
description: "Decompose a function into input categories before expanding combinations."
---

# Decompose a function into input categories before expanding combinations

1. Split the function into decisions and determine which inputs each actually reads. Under each category list meaningful choices and constraints.
2. Draw a classification tree of subfunctions, categories and choices. Form feasible test frames with one applicable choice per category. Enumerate dependent categories only on relevant branches.
3. Return the tree and concrete witnesses. Compare against a flat cross product and restore any cross-branch interaction lost by decomposition.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 134–138.
