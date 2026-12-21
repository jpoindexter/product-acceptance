---
name: bdd-refactor-gherkin
description: "Repair verbose or UI-bound Gherkin while preserving business meaning."
---

# Repair verbose or UI-bound Gherkin while preserving business meaning

1. Identify the rule, meaningful actor and distinguishing facts. Capture all current observable promises.
2. Replace click scripts with domain actions, split unrelated outcomes and move incidental values into named fixtures. Keep details that change the decision.
3. Return before and after cases with a mapping of preserved assertions and any newly exposed ambiguity.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 7.6.1, 7.6.2, 7.6.3, 7.6.4, 7.6.5, 7.6.6, 7.6.7, 7.7. PDF pages 215–229, 232–235.
