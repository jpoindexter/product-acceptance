---
name: mst-all-transition-plus
description: "Apply all-transition+ coverage by exercising self-loops before leaving each state."
---

# Apply all-transition+ coverage by exercising self-loops before leaving each state

1. Inventory reachable edges by unique ID. For each state list distinct self-loops and every non-loop exit.
2. Cover every edge. For each exit build a feasible path that performs all its source state's self-loops before taking that exit. Check each arrival, using a follow-up action for hidden state.
3. Return an exit-by-loop coverage ledger and explicit infeasible orders. Plain edge coverage alone cannot establish this stronger criterion. Probe alternate orders if side effects may conflict.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

Use the [transition calculator](../../references/calculators.md#transitions) to locate missing exit witnesses. Inspect arrival assertions separately.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 112–114.
