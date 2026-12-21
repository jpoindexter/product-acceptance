---
name: mst-isolate-interaction
description: "Localize a failure in a combined test without assuming that only one input is wrong."
---

# Localize a failure in a combined test without assuming that only one input is wrong

1. Start with the exact failing combination and a nearby valid control. Identify independently adjustable factors and their expected contributions.
2. Restore one factor at a time to the control, keeping combinations valid. Compare intermediate effects as well as totals to expose cancellations.
3. Return the minimal interacting factors, candidate independent faults and a focused regression set. Mark correlations that cannot be separated.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 36–38, 139–141.
