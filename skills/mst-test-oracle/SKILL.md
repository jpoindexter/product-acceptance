---
name: mst-test-oracle
description: "Design an independent expected result when a test outcome is hard to calculate."
---

# Design an independent expected result when a test outcome is hard to calculate

1. Identify observable outputs and protected state. Record units, rounding and timing rules with the authoritative source.
2. Choose a worked example, independent reference, invariant or comparison suitable for the claim. Document what the oracle cannot distinguish.
3. Return reproducible inputs, a predicted observation and a deliberately wrong output that the oracle should reject. Leave unsupported expectations undecided.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 38–41.
