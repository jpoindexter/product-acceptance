---
name: loopeng-tool-throttle
description: "Verify tool call rate limits under contention. Apply this for Loop Engineering pattern 21. Record the provider window and quota key."
---

# Verify tool call rate limits under contention

1. Record the provider window and quota key.
2. Interleave two clients on the same key with a fake clock. Charge attempts atomically and honor explicit retry times.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

With one slot left and two simultaneous calls, admit only one. Show the queued ID, next eligible time and independent allowance of an unrelated key.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 287.
