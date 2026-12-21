---
name: mst-model-depth
description: "Choose black-box, gray-box or white-box domain suites for each CI stage."
---

# Choose black-box, gray-box or white-box domain suites for each CI stage

1. Derive a requirement-only baseline across every meaningful region. Record any agreed decomposition or code version used to narrow it.
2. For gray-box cases analyze each stage with its entry conditions. For white-box cases derive predicates from that exact implementation and compare with the baseline.
3. Return the full milestone suite and any interim subset, their assumptions and invalidation triggers. Recheck changed behavior against independent requirements before reusing a smaller regression set.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 205–216.
