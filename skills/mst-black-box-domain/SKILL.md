---
name: mst-black-box-domain
description: "Build a domain suite using only external behavior. Partition inputs by distinguishable outcomes and derive feasible near and far witnesses from the published policy."
---

# Build a domain suite using only external behavior

1. Partition inputs by distinguishable outcomes and derive feasible near and far witnesses from the published policy.
2. Hide implementation branches while choosing expected results. Include overlapping rejection reasons.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

Capacity and account status can each block entry. Test each alone and both together, recording which user-facing consequence the policy promises.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 3, PDF pages 205–210.
