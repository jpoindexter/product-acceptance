---
name: loopeng-usage-ledger
description: "Reconcile agent entitlement, usage metering and billing evidence."
---

# Reconcile agent entitlement, usage metering and billing evidence

1. Specify identity, plan, limits and the event that counts as billable. Distinguish provider spend from the customer charge. Assign stable request and attempt IDs.
2. Use mock records for denied access, concurrent requests at quota, a failed attempt, a successful retry and duplicate delivery. Reconcile trace, quota and invoice events under the supplied terms.
3. Return expected versus observed usage per request, unbillable work and reconciliation gaps. Never invent billing policy or create a live charge.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 18, PDF pages 236–238, 244–245, 266–267.
