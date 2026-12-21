---
name: loopeng-worker-drain
description: "Drain and retire an agent without losing work. Apply this for Loop Engineering pattern 57. Stop new assignments, inventory open leases and in-flight effects, then wait or transfer ownership under a bound."
---

# Drain and retire an agent without losing work

1. Stop new assignments, inventory open leases and in-flight effects, then wait or transfer ownership under a bound.
2. Compare accepted tasks with terminal and reassigned IDs.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

Terminate a worker between storing a result and acknowledging it. Recover by ID and prove that the result appears once.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 293.
