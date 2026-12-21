---
name: mst-odt-input
description: "Prepare and validate a local input file for the book's ODT tool format."
---

# Prepare and validate a local input file for the book's ODT tool format

1. Declare semicolon-separated variables in fixed order with bool, int or num and explicit precision where necessary. Use a decimal point. Keep spaces outside expressions.
2. Write one conjunction per line with one cell per variable. Use `*` for unrestricted input, comparisons or bracketed intervals for constraints, and a `$` prefix only for a guaranteed precondition.
3. Return a local draft and a decoded rule per row. Check cell count, precision, strictness and empty intersections. Example header `quota(int);enabled(bool)` with row `[1,8);true`. No upload or tool execution is implied.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 257–259.
