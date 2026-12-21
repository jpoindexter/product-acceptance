---
name: istqb-prioritize-tests
description: "Order runnable cases under limited time."
---

# Order runnable cases under limited time

1. Map prerequisites, customer priorities, risk, execution cost and unique coverage.
2. Order by the chosen objective. Recompute added coverage after each selection and move prerequisites ahead of dependents.
3. Return a feasible run order, the cutoff and exposure left by skipped cases.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by ISTQB® and the CTFL authors, *Foundation Level Syllabus* v4.0.1 (2024), FL objectives 5.1.5. PDF pages 50.
