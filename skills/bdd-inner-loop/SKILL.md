---
name: bdd-inner-loop
description: "Drive internal implementation from a failing outer acceptance test."
---

# Drive internal implementation from a failing outer acceptance test

1. Reproduce one unmet external example. Find the first missing collaborator behavior and express it as a focused failing unit example.
2. Satisfy the local example with the smallest permitted change. Rerun the outer test after each step to discover what is still missing.
3. Refactor only with both levels green. Return the sequence of failures, final observations and any change to the original contract.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 3.5.4, 2.3.7. PDF pages 83–96, 54–57.
