---
name: bdd-screenplay-tasks
description: "Compose user goals from smaller Screenplay tasks."
---

# Compose user goals from smaller Screenplay tasks

1. Select a goal and identify repeated steps and legitimate variations.
2. Compose interactions in domain order, injecting only meaningful choices. Keep one-use details local and delegate nested tasks to the same actor.
3. Return the task interface and trace for an alternate case. Confirm failures retain the identity of the failing interaction.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 12.9.1, 12.9.2. PDF pages 362–365.
