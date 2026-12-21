---
name: mst-coverage-gap
description: "Reconcile intended test selection with runtime coverage."
---

# Reconcile intended test selection with runtime coverage

1. List model obligations such as range boundaries or transitions before looking at execution. Map each to planned examples.
2. Compare selected cases with observed execution of the intended branches and actual output checks. Keep separate denominators.
3. Return selected but unexecuted, executed but unasserted and unmodeled behavior. Add a check where a wrong result could be invisible.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 35–37.
