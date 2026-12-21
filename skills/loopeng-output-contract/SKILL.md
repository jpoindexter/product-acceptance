---
name: loopeng-output-contract
description: "Gate structured loop output before consumption. Apply this for Loop Engineering pattern 65. Freeze the expected response version."
---

# Gate structured loop output before consumption

1. Freeze the expected response version.
2. Parse the entire response, validate required fields and allowed values, then check domain invariants before handing data to another tool.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A syntactically valid response contains a negative item count. Reject it before consumption and record the failing field and revision.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 294.
