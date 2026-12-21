---
name: mst-boundary-vs-rule
description: "Choose between boundary-first and rule-first domain optimization. Generate a cut ledger from input intervals and a separate outcome ledger from the policy."
---

# Choose between boundary-first and rule-first domain optimization

1. Generate a cut ledger from input intervals and a separate outcome ledger from the policy.
2. Merge compatible witnesses within each design, then cross-check which outcome combinations each smaller set misses.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

The same amount threshold applies to two account types with different fees. A cut witness for one type cannot establish both outcomes. Keep a second type-specific case.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 3, PDF pages 169–179.
