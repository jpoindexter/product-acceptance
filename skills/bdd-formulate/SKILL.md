---
name: bdd-formulate
description: "Convert agreed examples to readable Gherkin rules and scenarios."
---

# Convert agreed examples to readable Gherkin rules and scenarios

1. Name the feature's benefit, rule and a scenario title that predicts the behavior.
2. Use Given for minimal starting facts, When for the event and Then for an observable result. Use And or But for related clauses and comments only for essential rationale.
3. Return a feature excerpt and its source IDs. Read each scenario alone and flag unstated expectations.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 7.1, 7.2.1, 7.2.2, 7.2.3, 7.2.4, 7.2.5, 7.5. PDF pages 193–202, 214–215.
