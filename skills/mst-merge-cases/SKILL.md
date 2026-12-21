---
name: mst-merge-cases
description: "Reduce symbolic test cases without losing selection obligations."
---

# Reduce symbolic test cases without losing selection obligations

1. Represent each field as allowed values or an interval with explicit precision. Annotate each row with the obligations and observable effects it must preserve.
2. Intersect field constraints and check joint feasibility including cross-field dependencies. Merge only if one assignment witnesses all original obligations and no output is masked.
3. Return concrete witnesses, original-to-merged IDs, recomputed outcomes and before/after counts. Recheck each original obligation and describe the result as a heuristic unless minimality is proven.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 170–177, 187–189.
