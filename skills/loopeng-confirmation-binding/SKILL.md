---
name: loopeng-confirmation-binding
description: "Bind a confirmation to one operation. Apply this for Loop Engineering pattern 30. Capture actor, target, payload, cost, expiry and revision in a pending decision."
---

# Bind a confirmation to one operation

1. Capture actor, target, payload, cost, expiry and revision in a pending decision.
2. Compare all fields immediately before dispatch and consume each approval once.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

Change the recipient after approval. Require a new decision. Replay the original response twice and show at most one matching effect.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 288.
