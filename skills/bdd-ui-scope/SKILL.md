---
name: bdd-ui-scope
description: "Decide which acceptance criteria actually require browser execution."
---

# Decide which acceptance criteria actually require browser execution

1. Classify checks by journey, screen-specific rule, rendering or underlying business decision.
2. Keep representative paths and visible differences in the browser. Move rule permutations to a lower interface only when it preserves the evidence.
3. Return layer assignments and identify user-visible failures a lower-level check could miss.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 10.1, 10.2.1, 10.2.2, 10.2.3, 10.2.4, 10.2.5. PDF pages 286–291.
