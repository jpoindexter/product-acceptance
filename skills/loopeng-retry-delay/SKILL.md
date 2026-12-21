---
name: loopeng-retry-delay
description: "Check error backoff against a deadline. Apply this for Loop Engineering pattern 6. Build a retry timeline by failure class using the configured delay, cap, jitter and remaining runtime."
---

# Check error backoff against a deadline

1. Build a retry timeline by failure class using the configured delay, cap, jitter and remaining runtime.
2. Use a fake clock and a retryable read. Reset the streak only after recovery.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

At second eight of ten a three-second delay cannot fit. Record exhaustion and skip dispatch. A permanent refusal should bypass the timer entirely.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 284.
