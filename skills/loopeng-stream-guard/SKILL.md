---
name: loopeng-stream-guard
description: "Test guardrails before a stream becomes visible. Apply this for Loop Engineering pattern 66. Map each path from generation to display and logging."
---

# Test guardrails before a stream becomes visible

1. Map each path from generation to display and logging.
2. Use harmless marked fixtures to test checks across chunk boundaries and when the checker is unavailable.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

Split a blocked test marker across two chunks. Verify zero exposed markers in every destination and an explicit interrupted state.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 294.
