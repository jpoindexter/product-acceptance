---
name: loopeng-prompt-pruning
description: "Test prompt compression by removing one section at a time. Apply this for Loop Engineering pattern 77. Version the full prompt and mark required constraints."
---

# Test prompt compression by removing one section at a time

1. Version the full prompt and mark required constraints.
2. Ablate one section per trial on fixed normal and exception cases. Measure input savings and behavior changes.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

Removing a rare cancellation example saves tokens but breaks refunds. Restore it and verify the combined shortened prompt again.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 296.
