---
name: loopeng-nested-budget
description: "Allocate scarce time and tokens across nested agent tasks."
---

# Allocate scarce time and tokens across nested agent tasks

1. List dependency-ready tasks, expected value, worst-case resource use and mandatory completion work. Reserve capacity for integration and reporting.
2. Order ready tasks by impact and cost. Give each child a sublimit inside the parent limit. Simulate an overrun and cancellation while another child still has pending work.
3. Return a reconciled parent and child ledger, protected obligations and deferred queue. Do not double count allocations or spend the same reserve twice.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix B, PDF pages 41–46, 168–172, 284–285, 296.
