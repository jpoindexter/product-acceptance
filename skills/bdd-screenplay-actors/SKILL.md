---
name: bdd-screenplay-actors
description: "Model independent Screenplay actors and abilities."
---

# Model independent Screenplay actors and abilities

1. Name participants, goals, permissions and external channels needed by the scenario.
2. Give each actor only the required ability instances. Keep sessions, memory and resources separate even for identical roles.
3. Return an actor-to-ability map and verify a second actor cannot inherit the first actor's identity or private state.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 12.1, 12.2, 12.3, 12.6. PDF pages 344–349, 356–357.
