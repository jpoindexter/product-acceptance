---
name: mst-delta-debug
description: "Minimize a failure-inducing input with delta debugging."
---

# Minimize a failure-inducing input with delta debugging

1. Define a deterministic check for the specific failure and record a passing control. Keep order, duplicates and input validity intact.
2. Try subsets and complements from the same reset state. Retain a smaller reproducer only for the same failure. Increase granularity until testing single removals, tracking invalid trials separately.
3. Return the reduced input, original size, replay and deletion results. Claim one-removal minimality only after checking each element. A global minimum is not guaranteed.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 228–230, 246–247.
