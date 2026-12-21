---
name: mst-state-split
description: "Split a model state using a distinguishing continuation. Collect histories mapped to a single state."
---

# Split a model state using a distinguishing continuation

1. Collect histories mapped to a single state.
2. Apply the same permitted suffix to each and compare enabled actions and outputs. Split only where a difference is observable.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

Two active accounts show the same badge but only one can renew. Use renewal to distinguish them and rerun predecessor paths against the split.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 2, PDF pages 91–98.
