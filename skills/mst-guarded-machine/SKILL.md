---
name: mst-guarded-machine
description: "Choose explicit FSM states or an extended state machine with guard variables."
---

# Choose explicit FSM states or an extended state machine with guard variables

1. Enumerate a short chain of repeated actions. Compare explicit states with a counter or other variable tracking the same history.
2. Define initialization, guard evaluation order, updates and reset. Replay concrete data through every proposed path and record the first impossible guard.
3. Return the state graph and a feasibility table. Check overlap, missing transitions and off-by-one errors at the guard boundary.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 86–91.
