---
name: mst-refresh-regression
description: "Decide which old tests to keep when code or requirements change."
---

# Decide which old tests to keep when code or requirements change

1. Compare the previous contract, environment, known fault and observed oracle with the new candidate.
2. Retain deterministic controls for unchanged promises. For changed rules preserve the historical evidence, revise expected behavior under a new ID where material and add examples for new risks.
3. Return keep, revise and retire decisions with reasons. Rerunning unchanged examples checks recurrence but leaves newly introduced behavior unexamined.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 49–56.
