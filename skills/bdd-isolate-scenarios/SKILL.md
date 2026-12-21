---
name: bdd-isolate-scenarios
description: "Remove order dependence from chained scenarios."
---

# Remove order dependence from chained scenarios

1. Run a suspect scenario alone and compare with its suite context where permitted.
2. Replace inherited state with explicit prerequisites, independent fixtures and a fresh actor. Keep one coherent journey together when sequence itself is the rule.
3. Return isolated and reordered results plus the leaked dependency and a parallel-run risk check.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 7.6.8. PDF pages 229–232.
