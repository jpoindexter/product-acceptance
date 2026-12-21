---
name: mst-compose-models
description: "Reuse a shared starting state or labeled submodel across journeys."
---

# Reuse a shared starting state or labeled submodel across journeys

1. Identify a repeated prefix and specify what must be true about data, identity and environment at its exit.
2. Reference the labeled submodel from each caller. Expand the setup into an actual path, check for recursive references and compare caller preconditions with the exit contract.
3. Return expanded paths and caller-specific differences. Matching state names alone cannot prove equivalent data.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 112–113.
