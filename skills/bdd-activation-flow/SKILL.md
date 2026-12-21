---
name: bdd-activation-flow
description: "Verify a confirmation workflow across pending and active account states."
---

# Verify a confirmation workflow across pending and active account states

1. Use synthetic accounts and a controlled local confirmation fixture. Define the allowed capabilities before and after confirmation.
2. Correlate the intended recipient with the fixture, perform the approved transition once and independently read account status. Keep confirmation material out of logs.
3. Return state changes and proof of account isolation. Distinguish application activation from actual external message delivery.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 13.4.4, 13.4.5. PDF pages 386–390.
