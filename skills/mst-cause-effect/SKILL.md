---
name: mst-cause-effect
description: "Translate constrained input conditions into a cause-effect graph."
---

# Translate constrained input conditions into a cause-effect graph

1. List input facts and observable effects as separate nodes. Connect them using explicit logical operators and mark exclusions or prerequisites.
2. Trace each effect back to combinations of causes. Convert feasible combinations into decision-table rules without losing constraints.
3. Return the graph, derived rules and contradictions. Check that removing an essential cause changes the predicted effect.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 134–138.
