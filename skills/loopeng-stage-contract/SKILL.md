---
name: loopeng-stage-contract
description: "Verify sequential worker handoffs. Apply this for Loop Engineering pattern 47. Write producer and consumer contracts including units, evidence IDs, version and failure state."
---

# Verify sequential worker handoffs

1. Write producer and consumer contracts including units, evidence IDs, version and failure state.
2. Feed actual stage output to the next fixture without manual cleanup.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A research stage omits its evidence ID. Stop drafting at the boundary, identify the producer and resume only from a corrected artifact.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 292.
