---
name: mst-design-contract
description: "Specify the test design for a single condition before generating cases."
---

# Specify the test design for a single condition before generating cases

1. Extract a falsifiable condition and link it to the requirement, component and risk. Identify permitted input ranges and whether invalid input handling is in scope.
2. State the assumed fault class, single or interacting faults, technique, selection criterion, environment and CI constraints.
3. Return a design record with expected evidence and a counterexample the chosen technique could miss. Escalate ambiguous inputs before calculating coverage.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 30–38.
