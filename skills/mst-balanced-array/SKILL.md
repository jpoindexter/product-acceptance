---
name: mst-balanced-array
description: "Check whether a proposed orthogonal test array balances factor combinations."
---

# Check whether a proposed orthogonal test array balances factor combinations

1. Define the levels per factor, interaction strength and intended replication count. Separate constrained factors from freely combinable ones.
2. For each group of columns at that strength tally every tuple of levels, including absent tuples. Compare observed frequencies to the required balance.
3. Return the frequency tables and imbalances. If constraints force substitutions, recompute coverage and withdraw the orthogonality claim unless balance still holds.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 143–144.
