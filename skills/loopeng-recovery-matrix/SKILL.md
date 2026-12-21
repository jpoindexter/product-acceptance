---
name: loopeng-recovery-matrix
description: "Choose retry, correction, fallback or escalation by failure class."
---

# Choose retry, correction, fallback or escalation by failure class

1. Classify the observation as transient, invalid input, unsupported capability, policy denial or uncertain external effect. Check whether anything committed.
2. For a safe transient request cap attempts, backoff with jitter and elapsed time. Change invalid input only with evidence. Stop on denied authority and reconcile unknown writes before retry.
3. Return a failure-by-action matrix with stop conditions, fallback evidence and one no-retry example. Preserve the original deadline and spend ceiling. Compare fallback outcomes with the primary service on the same fixtures, including when both fail.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 12, PDF pages 143–148, 151–154, 158–160, 284, 287.
