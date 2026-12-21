---
name: mst-path-oracle
description: "Attach expected results to generated paths when the same step has multiple valid responses."
---

# Attach expected results to generated paths when the same step has multiple valid responses

1. Select an action reached from two different prefixes and identify prior values or state that change its expected response.
2. Derive each outcome at path expansion from the governing rule. Replace a global assertion with a path-specific one and identify where a prior failure invalidates later observations.
3. Return prefix, action, predicted response and earliest meaningful assertion for each case. Never record the candidate output as the expected answer without independent validation.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 66–72.
