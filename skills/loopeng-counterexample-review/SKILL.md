---
name: loopeng-counterexample-review
description: "Validate objections from a critical reviewer. Apply this for Loop Engineering pattern 63. Give a separate reviewer the claim and observable contract."
---

# Validate objections from a critical reviewer

1. Give a separate reviewer the claim and observable contract.
2. Request a minimal counterexample and predicted failure. Replay it in isolation and classify reproduced defects separately from hypotheses.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A reviewer predicts duplicate events on retry. Inspect event IDs after a repeated request. Two log entries alone cannot establish duplicate effects.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 294.
