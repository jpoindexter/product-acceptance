---
name: mst-switch-coverage
description: "Choose sequence length for adjacent-transition coverage without path explosion."
---

# Choose sequence length for adjacent-transition coverage without path explosion

1. Find a failure that individual edge coverage would miss. Determine how many consecutive transitions are relevant.
2. For a chosen nonnegative n enumerate reachable windows of n + 1 transitions, including loops within bounds. Reject impossible windows with reasons and add setup prefixes.
3. Return covered and uncovered windows, estimated run cost and a stop rule. If depth is unaffordable, encode meaningful history as states and retry.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 76–82.
