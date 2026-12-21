---
name: mst-response-completion
description: "Complete missing oracles in a two-phase model. List everything a step can change and compare it with the generator’s abstract response."
---

# Complete missing oracles in a two-phase model

1. List everything a step can change and compare it with the generator’s abstract response.
2. Add a concrete expected value or follow-up probe for each omitted effect. Recompute from the original requirement.
3. Return the rule, feasible inputs or action sequence, expected outcomes and the defect each witness could expose. Flag impossible cases. Keep unexecuted checks open.

## Worked check

A line removal is acknowledged but a discount remains. Validate the new total and eligibility in addition to the acknowledgment.

## Source

Original adaptation informed by István Forgács and Attila Kovács, *Modern Software Testing Techniques*, chapter 2, PDF pages 114–122.
