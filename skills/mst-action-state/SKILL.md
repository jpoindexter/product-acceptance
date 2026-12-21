---
name: mst-action-state
description: "Build an action-state model that mixes simple actions with history-sensitive checkpoints."
---

# Build an action-state model that mixes simple actions with history-sensitive checkpoints

1. Start from a reproducible state. For each requirement write the action, observable responses and meaningful arrival state. Retain the action even if the response is delayed.
2. Expand alternate actions from each reachable state. Omit a state only where the same future behavior is preserved. Mark deferred assertions and how to observe them.
3. Return labeled paths and an arrival check for each state. Walk a normal path and a recovery path, comparing expectations with the source.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 104–114.
