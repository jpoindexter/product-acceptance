---
name: loopeng-trace-redaction
description: "Test agent log redaction without losing auditability."
---

# Test agent log redaction without losing auditability

1. Map sensitive fields across inputs, tool payloads, errors, caches and exports. Use fictional markers and define which event IDs must survive.
2. Simulate ordinary and exceptional paths. Check every sink for raw markers, including nested fields and repeated identifiers. Verify event order, actor and effect can still be reconciled. Verify that access-scoped audit records preserve tamper evidence and record the reason code for each decision.
3. Return a sink-by-field result and residual gaps. Keep hidden reasoning and secrets out of logs. Limit retained evidence to what the audit requires.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix B, PDF pages 86, 124–129, 155–158, 295.
