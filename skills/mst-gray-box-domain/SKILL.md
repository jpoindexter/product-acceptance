---
name: mst-gray-box-domain
description: "Reduce domain tests using known validation stages. Order the disclosed checks, then satisfy earlier guards to reach each later boundary."
---

# Reduce domain tests using known validation stages

1. Order the disclosed checks, then satisfy earlier guards to reach each later boundary.
2. Compare the reduced set against the independent behavior model and keep a witness for precedence.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

A disabled account masks the storage quota rule. Re-enable the account for quota tests and retain a separate case where both reject.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 3, PDF pages 210–216.
