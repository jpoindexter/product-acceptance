---
name: bdd-creation-receipt
description: "Capture server-assigned resource identity from a creation response. Record the expected status and promised identifier location."
---

# Capture server-assigned resource identity from a creation response

1. Record the expected status and promised identifier location.
2. Check the returned identifier against the created entity and use it to drive an independent read. Keep cleanup scoped to confirmed fixture IDs.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

A successful status contains a stale identifier for a different customer. Fail the linkage and prevent cleanup against the unrelated record.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 13, PDF pages 380–386.
