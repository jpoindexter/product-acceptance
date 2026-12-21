---
name: bdd-actor-context
description: "Carry business context through a Serenity/JS specification."
---

# Carry business context through a Serenity/JS specification

1. Identify persona details needed across steps and the facts that must remain visible to the reader.
2. Bind domain phrases to actors, keep typed notes per actor and pass them through domain tasks to adapters. Avoid mutable global context.
3. Return a scenario and context ownership map. Check that actors with similar details still resolve independently.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 14.2.1, 14.2.2, 14.2.3, 14.3. PDF pages 410–421.
