---
name: loopeng-tool-join
description: "Join concurrent tool results by request ID. Apply this for Loop Engineering pattern 86. Prove requests have independent inputs and effects."
---

# Join concurrent tool results by request ID

1. Prove requests have independent inputs and effects.
2. Issue fixture calls with unique IDs. Permute reply order, omit one and compare the joined result with serial execution.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

Two quotes return in reverse order. Retain the right currency for each supplier and leave a missing quote explicitly unresolved.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 297.
