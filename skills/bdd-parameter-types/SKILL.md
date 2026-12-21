---
name: bdd-parameter-types
description: "Convert domain phrases into typed step parameters."
---

# Convert domain phrases into typed step parameters

1. List valid spellings and close invalid values, including whitespace and locale cases.
2. Prefer a built-in type where sufficient. Otherwise constrain the expression, capture only meaningful parts and transform through a single domain constructor.
3. Return accepted and rejected examples and test for overlap with adjacent definitions.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 8.4.3, 8.4.4. PDF pages 251–256.
