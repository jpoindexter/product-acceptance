---
name: mst-two-clause
description: "Create six discriminating cases for two independent ordered comparisons."
---

# Create six discriminating cases for two independent ordered comparisons

1. For each clause find the nearest satisfying and failing values using its own precision. For A OR B, design cases for (NOT A) AND (NOT B), then invert that result for the original rule. Switch strictness when complementing a comparison.
2. Combine both satisfying boundary values in one row and both interiors in another. For each clause add its near and far failures separately, keeping its partner true in the AND form.
3. Return the six rows with original truth values and expected effects. Check that each side can independently flip the result. A double failure may mask both mistakes.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 156–164.
