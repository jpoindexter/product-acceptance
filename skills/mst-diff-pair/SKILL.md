---
name: mst-diff-pair
description: "Design a limited interaction suite using diff-pair diversity."
---

# Design a limited interaction suite using diff-pair diversity

1. Select a diversity target t. For every value of each factor list distinct feasible partners in each other factor.
2. Add feasible rows that increase the most deficient partner counts. Track unique values in both directions. Repetition never increases diversity.
3. Return the smallest observed partner count and remaining gaps per factor-value pair. If fewer than t partners are possible, mark the constraint instead of claiming full coverage.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 143–144.
