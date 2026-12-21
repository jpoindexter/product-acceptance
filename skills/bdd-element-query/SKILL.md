---
name: bdd-element-query
description: "Select a nested widget by its domain content in Serenity/JS."
---

# Select a nested widget by its domain content in Serenity/JS

1. Name the collection, the identity of the desired item and the control within it.
2. Filter candidates using a question about visible content or stable identity. Scope the action to the unique match and evaluate lazily.
3. Return the query with duplicate, reordered and absent-item cases. Avoid silent first-match behavior.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 15.2.6. PDF pages 447–451.
