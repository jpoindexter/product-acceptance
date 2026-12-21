---
name: loopeng-dry-run-parity
description: "Verify a side-effect-free full rehearsal. Apply this for Loop Engineering pattern 73. Replace write adapters with recorders in an isolated environment."
---

# Verify a side-effect-free full rehearsal

1. Replace write adapters with recorders in an isolated environment.
2. Compare intended operation IDs and ordering to a fixture execution. Inspect storage, queues and outbound logs afterward.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A preview queues a real notification. Fail the rehearsal even when the primary data is unchanged and identify the leaking adapter.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 295.
