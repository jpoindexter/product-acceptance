---
name: mst-mutation-audit
description: "Evaluate a test suite by seeding one realistic fault at a time in a disposable copy."
---

# Evaluate a test suite by seeding one realistic fault at a time in a disposable copy

1. Establish a green baseline and a small set of plausible mistakes tied to rules. Change one operator, constant or update per variant. Keep production sources untouched.
2. Run the same cases against each isolated variant. Count a detection only for a meaningful outcome difference. Separate timeouts, invalid builds and unrelated failures.
3. Return a case-by-fault matrix with killed, surviving, equivalent and unresolved variants. State the denominator and assumptions. A mutation score cannot predict all real defects.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 41–45.
