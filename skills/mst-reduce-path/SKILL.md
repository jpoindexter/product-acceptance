---
name: mst-reduce-path
description: "Shorten a long failing action sequence while preserving the original failure."
---

# Shorten a long failing action sequence while preserving the original failure

1. Pin the candidate, starting data, final observation and symptom. Replay from a fresh fixture before simplifying.
2. Work backward from the failing action, retaining its prerequisites. Remove canceling pairs and unrelated blocks one at a time. Restore any block that changes the symptom.
3. Return the reduced steps, nearest passing control and evidence that the same failure remains. Keep the original trace for hidden dependencies.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 225–228.
