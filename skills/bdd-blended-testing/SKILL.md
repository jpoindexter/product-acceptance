---
name: bdd-blended-testing
description: "Combine API setup with UI interactions without weakening acceptance proof."
---

# Combine API setup with UI interactions without weakening acceptance proof

1. Identify the single behavior under test and which actions are prerequisites.
2. Use a lower interface for expensive setup only when it creates equivalent state. Exercise the target behavior through the required interface.
3. Return a boundary map and compare state to the full path. Record which bypassed steps still need independent testing.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 15.1.5. PDF pages 427–430.
