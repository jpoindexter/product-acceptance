---
name: mst-model-completeness
description: "Discover missing business rules through removal and re-entry sequences."
---

# Discover missing business rules through removal and re-entry sequences

1. Reach a state where an entitlement, option or computed value changes. Remove its trigger and then restore it through an alternate path.
2. Compare the resulting state with direct entry. Enumerate competing interpretations for restoration, recalculation and subsequent removal. Identify a next action that separates them.
3. Return the missing decision, counterexample traces and rule owner. Keep disputed paths open until clarified.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 95–103, 114–118.
