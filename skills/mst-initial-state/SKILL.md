---
name: mst-initial-state
description: "Reuse a model state with an executable setup prefix. Identify the source model, target state and all hidden facts required by the receiving model."
---

# Reuse a model state with an executable setup prefix

1. Identify the source model, target state and all hidden facts required by the receiving model.
2. Construct the shortest valid prefix and check a state witness before executing the imported path.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

A saved basket has two items but no owner. Reject it as setup for a signed-in checkout even if the visible totals match.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 2, PDF pages 104–112.
