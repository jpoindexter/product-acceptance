---
name: loopeng-effect-preview
description: "Verify that a tool preview matches the exact authorized change."
---

# Verify that a tool preview matches the exact authorized change

1. Read the target and revision, calculate the intended diff in isolation and identify affected resources, reversibility and required authority.
2. Bind confirmation to actor, target, payload, version and expiry. Exercise cancellation, stale state, changed arguments and duplicate confirmation against a mock.
3. Return the proposed diff, authorization result and independent readback for the approved path. Demand a new decision when scope changes. A preview must have zero external effects.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 4, PDF pages 38–39, 60–65, 288–289, 295.
