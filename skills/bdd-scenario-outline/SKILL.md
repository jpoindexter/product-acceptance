---
name: bdd-scenario-outline
description: "Choose between a Gherkin step table and a Scenario Outline."
---

# Choose between a Gherkin step table and a Scenario Outline

1. Determine whether rows form one collection for a single action or independent examples of one rule.
2. Use a step table for one collection. For repeated behavior use named placeholders with an Examples row per case and an explicit expected value.
3. Return expanded case identities and confirm a failing row can be isolated. Split examples with different causal rules.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 7.3.1, 7.3.2. PDF pages 202–206.
