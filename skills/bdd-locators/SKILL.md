---
name: bdd-locators
description: "Choose resilient web locators and improve UI testability."
---

# Choose resilient web locators and improve UI testability

1. Inspect the target in its real component context and identify stable semantics or deliberate test attributes.
2. Scope selectors to a meaningful parent. Avoid generated classes and position. Distinguish an optional collection from one required match.
3. Return a locator contract verified against repeated labels, changed ordering and the absent state.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 10.2.11, 10.2.12, 10.3. PDF pages 298–308, 316–317.
