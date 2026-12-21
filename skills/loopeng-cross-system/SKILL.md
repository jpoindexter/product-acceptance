---
name: loopeng-cross-system
description: "Verify an agent workflow that updates multiple systems."
---

# Verify an agent workflow that updates multiple systems

1. Map the triggering event, stable business key, system of record, field transformations and intended writes in dependency order.
2. Simulate duplicate delivery, a mid-sequence failure, late replies and an owner correction. Reconcile each destination before resuming. Specify permitted compensation for confirmed effects.
3. Return a per-system receipt ledger and resume point. Withhold final completion while required records disagree or an effect remains unknown.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 16, PDF pages 209–212, 216–220.
