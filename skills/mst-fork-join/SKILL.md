---
name: mst-fork-join
description: "Represent alternative model paths and safe joins without inventing sequences."
---

# Represent alternative model paths and safe joins without inventing sequences

1. Label shared steps with requirement IDs and mark the first point where alternatives become mutually exclusive.
2. Fork those actions into siblings. Join only when the shared suffix is feasible and preserves the expected effects from every incoming branch.
3. Expand one concrete path per branch. Return labels and outcomes, showing that no path performs mutually exclusive actions in sequence.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 108–112.
