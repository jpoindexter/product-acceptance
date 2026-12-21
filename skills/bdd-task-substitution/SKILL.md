---
name: bdd-task-substitution
description: "Design substitutable domain tasks outside-in."
---

# Design substitutable domain tasks outside-in

1. Start from a readable task call and define inputs that can alter the consequence.
2. Implement it with smaller tasks and interactions. Preserve a stable contract while substituting the means of performing one step.
3. Return two uses or implementations and compare outcomes under the same inputs. Surface any changed preconditions.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 15.1.1, 15.1.2, 15.1.3, 15.1.4, 15.1.6. PDF pages 423–427, 430–435.
