---
name: bdd-verification-task
description: "Implement reusable assertions with domain-specific failure messages."
---

# Implement reusable assertions with domain-specific failure messages

1. Define the expected consequence independently from the action's response.
2. Compose a read-only question and matcher into a named verification task. Resolve values at execution time in the actor's context.
3. Return expected and actual diagnostics from a passing case and a deliberately wrong value without disclosing sensitive data.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 15.1.7. PDF pages 435–440.
