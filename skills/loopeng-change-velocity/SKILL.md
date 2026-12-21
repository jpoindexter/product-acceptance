---
name: loopeng-change-velocity
description: "Limit cumulative changes across a rolling window. Apply this for Loop Engineering pattern 72. Define the scope, time window and units of change."
---

# Limit cumulative changes across a rolling window

1. Define the scope, time window and units of change.
2. Combine completed effects with active reservations across workers. Replay concurrent small edits at the boundary.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

Two batches of six target a ten-item cap. Block or split the second under policy and report when capacity becomes available.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 295.
