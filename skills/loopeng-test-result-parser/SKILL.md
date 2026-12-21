---
name: loopeng-test-result-parser
description: "Validate coding-agent grades against actual test collection. Use a structured local runner report with collected IDs, counts, exit status and timeouts."
---

# Validate coding-agent grades against actual test collection

1. Use a structured local runner report with collected IDs, counts, exit status and timeouts.
2. Reconcile executed tests with the expected manifest. Treat missing collection or a broken harness as inconclusive.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A report mentions a passing test in an error message but collected zero cases. Reject a positive grade and return the collection failure separately.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, chapter 10, PDF pages 111–112.
