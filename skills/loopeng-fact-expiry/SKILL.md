---
name: loopeng-fact-expiry
description: "Invalidate stale cached facts. Apply this for Loop Engineering pattern 38. Store source, observed time, scope and invalidation event for each fact."
---

# Invalidate stale cached facts

1. Store source, observed time, scope and invalidation event for each fact.
2. Replay reads before and after expiry, including a newer conflicting event.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A plan changes before its normal refresh time. Invalidate the cached entitlement immediately. If refresh fails, mark eligibility unknown.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 291.
