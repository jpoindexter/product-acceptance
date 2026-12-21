---
name: bdd-hooks
description: "Separate visible scenario context from technical setup and teardown."
---

# Separate visible scenario context from technical setup and teardown

1. Identify preconditions readers need to interpret a rule and resources the harness needs.
2. Keep shared domain facts in a short Background. Scope technical hooks with tags and scenario lifetime. Release owned resources after partial setup or failure.
3. Return the lifecycle and demonstrate that a failed case does not contaminate its successor.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 7.4.8, 8.5.1, 8.5.2. PDF pages 213–214, 260–266.
