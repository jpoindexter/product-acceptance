---
name: loopeng-wall-timeout
description: "Enforce a wall-clock deadline on hung tools. Apply this for Loop Engineering pattern 9. Start a monotonic timer before the first wait."
---

# Enforce a wall-clock deadline on hung tools

1. Start a monotonic timer before the first wait.
2. Propagate remaining time through every call. Simulate a hung adapter, cancel locally and reconcile late results by operation ID.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A service acknowledges after the deadline without a receipt. Report an unknown effect and prevent blind resubmission even if many steps remain.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 285.
