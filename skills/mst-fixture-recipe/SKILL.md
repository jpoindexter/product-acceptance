---
name: mst-fixture-recipe
description: "Make a difficult test setup reproducible across reruns."
---

# Make a difficult test setup reproducible across reruns

1. Identify all input and environment dependencies, versions, initial state and ownership. Choose synthetic data with explicit values or a recorded seed.
2. Define creation order, readiness probes, isolation and cleanup for disposable resources. Measure setup cost separately from execution.
3. Return a fixture recipe and two clean-start observations or an unrun plan. Never include private production records or credentials.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 38–41.
