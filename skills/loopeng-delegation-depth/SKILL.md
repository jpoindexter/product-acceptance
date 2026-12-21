---
name: loopeng-delegation-depth
description: "Bound recursive delegation. Apply this for Loop Engineering pattern 52. Give each child a parent ID, depth, scope and a share of the remaining budget."
---

# Bound recursive delegation

1. Give each child a parent ID, depth, scope and a share of the remaining budget.
2. Walk the resulting tree for cycles, enlarged permissions and leaked reservations.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A child requests the original job again. Reject the cycle, close its reservation and show that siblings still fit the parent cap.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 292.
