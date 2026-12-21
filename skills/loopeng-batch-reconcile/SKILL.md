---
name: loopeng-batch-reconcile
description: "Reconcile partial results in a batch loop. Apply this for Loop Engineering pattern 79. Assign stable per-item IDs and preserve the original manifest."
---

# Reconcile partial results in a batch loop

1. Assign stable per-item IDs and preserve the original manifest.
2. Shuffle results and inject missing, duplicate and failed replies. Classify each ID before retrying.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

Of four requests, two succeed, one fails and one is missing. Return the two successes once and reconcile the missing effect before any replay.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 296.
