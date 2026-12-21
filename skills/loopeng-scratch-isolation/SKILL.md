---
name: loopeng-scratch-isolation
description: "Check scratch memory isolation and expiry. Apply this for Loop Engineering pattern 36. Assign intermediate values to a run and step."
---

# Check scratch memory isolation and expiry

1. Assign intermediate values to a run and step.
2. Interleave two jobs using identical field names. Check reads after cancellation, retry and cleanup.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

Two carts store different subtotals. Require the retry to read only its own valid subtotal and a fresh run to see neither.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 290.
