---
name: loopeng-landmarks
description: "Preserve critical decisions when compressing long agent histories."
---

# Preserve critical decisions when compressing long agent histories

1. Mark authoritative constraints, approvals with scope and expiry, corrections, unresolved effects and key results by source ID. Separate recent events from durable landmarks.
2. Shrink the older history and retain a bounded window. Compare answers before and after compression using an early constraint, a later reversal and an unresolved action.
3. Return retained references, eviction reasons, token change and lost obligations. Re-fetch authoritative context or pause if essential state will not fit.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 8, PDF pages 79–86, 290–291.
