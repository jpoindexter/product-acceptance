---
name: mst-four-point
description: "Probe an ordered threshold using four-point boundary tests."
---

# Probe an ordered threshold using four-point boundary tests

1. Normalize the comparison, unit, domain and smallest representable increment. When the threshold is representable, it is OFF for a strict comparison and ON for an inclusive one. Otherwise bracket the true cut with adjacent feasible values, documenting the rounding rule.
2. Choose the closest accepted and rejected values, then a different interior and exterior value away from that border. For integer x > 12 try 13 ON, 12 OFF, 18 IN and 7 OUT.
3. Return four predicted decisions and the independent effect to observe. Flag missing points in a narrow domain. Avoid assuming a continuous real number has a nearest neighbor.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 145–154.
