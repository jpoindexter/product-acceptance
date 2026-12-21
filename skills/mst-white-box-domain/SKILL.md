---
name: mst-white-box-domain
description: "Bind a branch-derived suite to a code revision. Map actual comparisons and short-circuit order to feasible branch witnesses."
---

# Bind a branch-derived suite to a code revision

1. Map actual comparisons and short-circuit order to feasible branch witnesses.
2. Record the implementation revision, verify executed branches and compare with independent requirements before reuse.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

A missing eligibility check creates no uncovered branch. Show the absent requirement explicitly and invalidate branch witnesses after a predicate rewrite.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 3, PDF pages 216–219.
