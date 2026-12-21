---
name: mst-model-crosscheck
description: "Cross-check a textual action-state model against a statechart."
---

# Cross-check a textual action-state model against a statechart

1. Project each labeled step into its source, action and target, retaining response and guard annotations separately.
2. Compare enabled actions, loops, joins and reachable exits from both views. Inspect every apparent edge that depends on hidden data.
3. Return missing transitions, infeasible traversals and ambiguous merges. Resolve mismatches against requirements before generating more paths.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 122–125.
