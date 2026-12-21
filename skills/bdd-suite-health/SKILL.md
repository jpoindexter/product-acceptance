---
name: bdd-suite-health
description: "Triage an unreliable or hard-to-maintain acceptance suite."
---

# Triage an unreliable or hard-to-maintain acceptance suite

1. Group failures by shared dependency, data collision, nondeterminism, stale rule or product defect.
2. Reproduce the earliest failure alone and in sequence. Fix the smallest demonstrated cause while retaining the original assertion.
3. Return a failure inventory, ownership, focused rerun and remaining uncertainty. Preserve unimplemented cases separately.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 9.1. PDF pages 272–274.
