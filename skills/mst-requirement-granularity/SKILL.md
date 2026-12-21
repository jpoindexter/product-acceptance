---
name: mst-requirement-granularity
description: "Choose requirement detail that permits precise tests without unnecessary churn."
---

# Choose requirement detail that permits precise tests without unnecessary churn

1. Trace a coarse promise into independently failing conditions. Identify which details change outcomes and which describe only the current implementation.
2. Split on independently testable decisions and keep shared behavior at the parent. Walk one change through affected examples.
3. Return a parent-to-condition map with redundant details removed, missing observable outcomes and the examples that would need revision.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 45–48.
