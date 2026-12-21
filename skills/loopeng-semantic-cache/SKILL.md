---
name: loopeng-semantic-cache
description: "Test approximate reuse near a semantic boundary. Apply this for Loop Engineering pattern 78. Require exact authorization and freshness checks before similarity matching."
---

# Test approximate reuse near a semantic boundary

1. Require exact authorization and freshness checks before similarity matching.
2. Build paraphrases and near misses with different entities, negations or dates. Log false hits separately.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

Two requests differ only by a cancellation word. Reject a reused confirmation despite high similarity and show the matched record ID.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, appendix B, PDF pages 296.
