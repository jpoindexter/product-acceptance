---
name: bdd-ability-adapter
description: "Introduce a new Screenplay ability for an unsupported client."
---

# Introduce a new Screenplay ability for an unsupported client

1. Identify the smallest operations an interaction and a question need from the client.
2. Wrap the client behind a typed ability, attach it to the authorized actor and keep resource cleanup with its owner. Keep client APIs out of domain tasks.
3. Return a read and write contract against a disposable double. Check missing ability, per-actor isolation and cleanup on error.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 12.6, 12.7. PDF pages 356–358.
