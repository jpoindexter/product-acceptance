---
name: mst-adaptive-combinations
description: "Use prior test results to select the next combinations under a budget."
---

# Use prior test results to select the next combinations under a budget

1. Record a reproducible seed, allowed factor values, constraints, a run budget and an initial sample.
2. After each batch score untested tuples and nearby variants of failures. Retain some independent randomized rows for unexplored regions. Reject impossible assignments before execution.
3. Return selected rows, reasons, observed coverage and remaining blind spots. Keep the seed and selected order for replay.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 143–144.
