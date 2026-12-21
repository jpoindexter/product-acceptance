---
name: mst-odt-boundaries
description: "Generate optimized domain tests starting from several overlapping boundaries."
---

# Generate optimized domain tests starting from several overlapping boundaries

1. Extract comparisons, units and precedence from requirements. Expand implicit else guards and identify conditions required to reach each rule.
2. Build symbolic rows for boundary, adjacent failure and farther values. Record unaffected fields as unconstrained. Merge compatible rows while retaining every rule's activation conditions.
3. Return concrete values, independent expected results and a map of preserved obligations. Verify the broadest plausible decision structure rather than assuming a particular branch order.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 169–177.
