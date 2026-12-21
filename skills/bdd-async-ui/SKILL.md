---
name: bdd-async-ui
description: "Replace brittle sleeps with meaningful waits in asynchronous UI tests."
---

# Replace brittle sleeps with meaningful waits in asynchronous UI tests

1. Identify the event and distinguish old content, intermediate loading and the final business state.
2. Wait within a bounded interval for the target condition tied to this action. Reacquire replaced elements and capture last observed state on timeout.
3. Return the condition and slow, immediate and failed-response observations. Never replay a mutating action merely to wait.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition (Manning, 2023), sections 10.2.15. PDF pages 313–316.
