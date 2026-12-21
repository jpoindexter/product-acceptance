---
name: loopeng-confidence-routing
description: "Test confidence-based handoff decisions. Apply this for Loop Engineering pattern 68. Pair each confidence score with verified correctness and severity."
---

# Test confidence-based handoff decisions

1. Pair each confidence score with verified correctness and severity.
2. Choose a review boundary on development cases. Measure missed errors and review load on untouched cases.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

One high-confidence failure causes an irreversible action. Surface it separately and preserve mandatory approvals regardless of score.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 294.
