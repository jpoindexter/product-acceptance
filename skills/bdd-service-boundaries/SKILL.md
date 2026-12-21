---
name: bdd-service-boundaries
description: "Test workflows that depend on downstream services or delayed messages."
---

# Test workflows that depend on downstream services or delayed messages

1. Map the triggering action, outbound contract, recipient and expected subsequent state.
2. Use a controlled receiver or test double to capture the interaction. Correlate by scenario and check delay, failure or duplicate effects within an agreed window.
3. Return observed handoff and limitations. Separate proof of dispatch from proof of downstream receipt.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 13.5. PDF pages 391–392.
