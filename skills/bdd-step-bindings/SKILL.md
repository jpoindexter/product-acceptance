---
name: bdd-step-bindings
description: "Bind Gherkin steps to thin reusable Cucumber definitions."
---

# Bind Gherkin steps to thin reusable Cucumber definitions

1. Collect distinct sentence shapes and identify changing values. Reuse matching definitions first.
2. Choose specific expressions and typed arguments, delegating business actions and observations to separate adapters.
3. Return a step-to-handler map. Dry-run for undefined or ambiguous matches and execute a failure control to expose empty handlers.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 3.5.4, 8.1.1, 8.4.1, 8.4.2. PDF pages 83–96, 238–240, 248–251.
