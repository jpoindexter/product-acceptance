---
name: bdd-personas
description: "Replace incidental scenario data with reproducible named personas."
---

# Replace incidental scenario data with reproducible named personas

1. Identify the attributes determining eligibility or permissions. Pick synthetic names and reveal decisive traits in the scenario.
2. Store stable defaults in a fixture or existing HOCON configuration. Apply overrides on fresh copies and isolate generated identifiers.
3. Return a persona dictionary with a contrasting example that differs in exactly one rule-relevant trait.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 9.2.1, 9.2.2. PDF pages 274–276.
