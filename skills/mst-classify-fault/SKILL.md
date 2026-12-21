---
name: mst-classify-fault
description: "Distinguish a wrong branch from a wrong calculation using the specification."
---

# Distinguish a wrong branch from a wrong calculation using the specification

1. Write the deciding condition and resulting operation separately. Select inputs that cross the decision and inputs that vary within a single region.
2. Compare the path or its visible proxy with the intended rule, then compare the computed output. Pick another value if both paths accidentally give the same answer.
3. Return a control-flow, computation, mixed or unresolved diagnosis and the smallest discriminating case. A wrong total alone cannot identify the branch.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 24–27.
