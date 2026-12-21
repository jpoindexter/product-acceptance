---
name: loopeng-state-invariants
description: "Reject inconsistent state transitions atomically. Apply this for Loop Engineering pattern 44. Specify invariants involving multiple fields and the expected prior revision."
---

# Reject inconsistent state transitions atomically

1. Specify invariants involving multiple fields and the expected prior revision.
2. Apply proposed changes in isolation. Validate the entire candidate before committing and publishing events.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

An order becomes delivered without a shipment ID. Show rejection with the old revision intact and no downstream notification.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 291.
