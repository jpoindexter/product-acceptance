---
name: bdd-eventual-outcome
description: "Verify an asynchronous API or batch outcome without repeating the command."
---

# Verify an asynchronous API or batch outcome without repeating the command

1. Capture a correlation identity and define terminal success, terminal failure and acceptable delay.
2. Submit once and poll a read-only observation at a bounded interval. Fail early for a terminal error and ignore unrelated or stale results.
3. Return a timestamped sequence, final state and unresolved status on timeout. Check that a late response from another run cannot satisfy the case.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 15.1.7. PDF pages 435–440.
