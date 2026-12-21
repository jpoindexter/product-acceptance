---
name: mst-stateless-model
description: "Build a compact action graph when prior history rarely changes the response."
---

# Build a compact action graph when prior history rarely changes the response

1. Map each requirement to a minimal action and response sequence. Preserve these baseline paths before extending the graph.
2. Add alternate paths and repeatable actions, constrain impossible sequences and simplify shared fragments. Choose a coverage level appropriate to the risk.
3. Return baseline and additional cases, guard rationale and requirements found ambiguous during walkthrough. Introduce explicit states when history changes a result.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 73–82.
