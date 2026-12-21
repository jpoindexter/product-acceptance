---
name: loopeng-spend-reserve
description: "Protect an agent budget while reserving enough to report partial work."
---

# Protect an agent budget while reserving enough to report partial work

1. Set hard per-run and shared ceilings from the approved budget. Estimate the next operation including tools, concurrent commitments and a final reporting reserve.
2. Before dispatch compare committed plus reserved plus worst-case next cost to the cap. Test exact equality, a refused operation, a late charge and a hung call. Enforce an independent time limit.
3. Return a ledger, first denied operation and truthful partial response. Reconcile reservations against actual usage and never raise the ceiling automatically.

See the [worked cases](../../references/loop-examples.md) for a concrete exercise.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 13, PDF pages 34–35, 161–175, 284–285, 296.
