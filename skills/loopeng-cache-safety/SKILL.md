---
name: loopeng-cache-safety
description: "Check exact and semantic agent caches for dangerous false hits."
---

# Check exact and semantic agent caches for dangerous false hits

1. Partition by authorization, identity, data revision and task semantics. Exclude sensitive or volatile results and any operation with an effect.
2. Compare exact keys, semantic neighbors and a no-cache control. Test a paraphrase, a changed quantity or polarity, a different tenant and expired source data.
3. Return hit rate, incorrect reuse, cost and freshness by slice. Choose invalidation rules from measured errors and bypass caching where mistakes are unacceptable.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 13, PDF pages 165–174, 287, 296.
