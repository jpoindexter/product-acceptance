---
name: mst-odt-test-first
description: "Use domain examples to drive implementation of a rule-heavy function."
---

# Use domain examples to drive implementation of a rule-heavy function

1. Tabulate requirements, precision, priorities and distinct outcomes before reading implementation. Check the rules for gaps, contradictions and duplication.
2. Select concrete cases with independently calculated answers. Start with a failing case and implement or request the smallest behavior needed. Continue one region at a time.
3. Return the case sequence, observed failures and refactor checks. Include a nearby input that would expose a boundary regression.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 199–205.
