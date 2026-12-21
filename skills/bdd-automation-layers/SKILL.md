---
name: bdd-automation-layers
description: "Untangle acceptance rules, business flows, tasks and technical adapters."
---

# Untangle acceptance rules, business flows, tasks and technical adapters

1. Trace one example from expectation to application calls. Mark duplicated workflows and technical leakage.
2. Keep the rule independent of UI details. Compose its journey from domain tasks and place driver operations behind small adapters.
3. Return the dependency chain and a substitution check showing a locator change need not alter the rule.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 9.3.1, 9.3.2, 9.3.3, 9.3.4. PDF pages 277–285.
