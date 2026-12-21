---
name: bdd-json-contract
description: "Assert meaningful JSON fields without coupling tests to unrelated data."
---

# Assert meaningful JSON fields without coupling tests to unrelated data

1. Identify required fields, types and optional extensions from the consumer contract.
2. Select the intended record by identity with JSONPath or an equivalent selector. Check cardinality, distinguish absent and null, and compare the required subset.
3. Return a minimal assertion with controls for a missing field, a wrong record and a harmless extra field.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 13.4.3, 13.4.5. PDF pages 384–386, 388–390.
