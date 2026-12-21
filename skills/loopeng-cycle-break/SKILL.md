---
name: loopeng-cycle-break
description: "Detect repeated no-progress calls and oscillating agent states."
---

# Detect repeated no-progress calls and oscillating agent states

1. Represent each step by normalized arguments, relevant state revision and result class. Distinguish a changed observation from a cosmetic rewrite.
2. Look for repeated misses and A-B-A cycles within a bounded history. Permit a justified poll with a deadline. Test a new evidence source or alternative method before stopping.
3. Return a minimal cycle, trigger, permitted escape and escalation. Verify legitimate retries with new data are preserved and repeated writes are never used as probes.

See the [worked cases](../../references/loop-examples.md) for a concrete exercise.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 4, PDF pages 34–37, 39–40, 132, 154, 284.
