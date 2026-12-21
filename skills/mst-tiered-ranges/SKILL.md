---
name: mst-tiered-ranges
description: "Cover adjacent intervals without testing every tier independently."
---

# Cover adjacent intervals without testing every tier independently

1. Normalize open and closed ends to the product's actual precision. Sort cuts, flag gaps or overlaps and define precedence.
2. Take the closest pair straddling each cut and a farther witness in both outer regions. Reuse an adjacent tier endpoint for an interior role only when the values are distinct.
3. Return a cut-to-case table with the selected calculation and expected value. Check single-value ranges separately and test rounding at the unit of comparison.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 154–155.
