---
name: loopeng-unknown-write
description: "Reconcile a timed-out agent write without repeating the effect."
---

# Reconcile a timed-out agent write without repeating the effect

1. Identify the business operation, authorized payload, durable idempotency key and target system. Separate dispatch evidence from commit evidence.
2. With a local double simulate lost acknowledgement after commit, confirmed rejection and an unavailable status lookup. Consult the authoritative receipt by original key before considering another attempt.
3. Return confirmed, refused or unknown status, effect count and safe next step. Hold an uncertain write for reconciliation. Only retry a confirmed safe operation within authority using its existing key.

See the [worked cases](../../references/loop-examples.md) for a concrete exercise.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 12, PDF pages 152–154, 158, 288.
