---
name: loopeng-message-order
description: "Test delayed and duplicate worker messages. Apply this for Loop Engineering pattern 58. Require correlation ID, sender, task revision and event ID."
---

# Test delayed and duplicate worker messages

1. Require correlation ID, sender, task revision and event ID.
2. Replay deliveries out of order, twice and after closure. Compare the resulting state history with the allowed transitions.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

An old progress update arrives after success. Preserve the terminal result and record a stale delivery without reopening the task.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 293.
