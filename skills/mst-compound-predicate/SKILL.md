---
name: mst-compound-predicate
description: "Reduce a mixed conjunction while keeping each atomic condition independently testable."
---

# Reduce a mixed conjunction while keeping each atomic condition independently testable

1. Classify each clause as ordered, equality, inequality or Boolean. Confirm independence and identify a satisfying baseline. Keep dependent inputs explicit.
2. Share satisfying rows where possible. For <, ≤, > or ≥ include a near and a farther failure, plus boundary and interior passes. For equality fail once below and once above. For ≠ fail at the excluded value and pass on both sides. Toggle flags both ways. Hold every other clause true for each failure.
3. Return the clause-by-case matrix with truth and expected business effect. Challenge it with one shifted bound or operator swap at a time. Revisit infeasible or masked clauses.

Use only authorized fixtures and actions. Link cases to the governing rule and keep proposed results separate from observed evidence.

## Source

Original procedure informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques* (Apress, 2024), PDF pages 165–167.
