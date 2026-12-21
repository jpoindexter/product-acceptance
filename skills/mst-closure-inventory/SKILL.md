---
name: mst-closure-inventory
description: "Reconcile unexecuted tests at closure. Freeze candidate and plan versions."
---

# Reconcile unexecuted tests at closure

1. Freeze candidate and plan versions.
2. Partition planned IDs into observed pass, observed failure, blocked and unrun. Reconcile replacements and preserve reusable fixtures with open risks.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

A rerun overwrites the original failure while two checks disappeared. Restore the failure history and keep the two IDs visible in the denominator.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 1, PDF pages 40–42.
