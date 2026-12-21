---
name: bdd-api-lifecycle
description: "Verify creation and persistence through an isolated service lifecycle."
---

# Verify creation and persistence through an isolated service lifecycle

1. Arrange synthetic data with a unique correlation key in an authorized test environment. Record initial state.
2. Create once, capture identity and query the stored record independently. Reconcile uncertain outcomes before retrying.
3. Report request result, readback and cleanup of owned test records only. Verify cleanup without concealing the original failure.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 13.4.1, 13.4.2, 13.4.4, 13.4.6. PDF pages 380–384, 386–388, 390–391.
