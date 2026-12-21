---
name: mst-two-phase-model
description: "Separate early model-based test design from later automation."
---

# Separate early model-based test design from later automation

1. Before implementation, express actions and outcomes at a level a domain reviewer can perform. Name exact limits where they determine behavior.
2. Generate and review abstract paths against the brief. When a candidate exists, bind each abstract step to concrete actions, data and independent observations.
3. Return a mapping from requirement to abstract path to executable case. Compare different concrete ways of satisfying the same step. Keep unbound steps open.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 69–73.
