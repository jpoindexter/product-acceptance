---
name: istqb-decision-table
description: "Find gaps and contradictions in combinations of business rules."
---

# Find gaps and contradictions in combinations of business rules

1. Write conditions and actions as rows with a column per combination. Mark impossible combinations with reasons.
2. Compare expected effects for each feasible column. Merge only when an input genuinely cannot change the action. Keep unknown outcomes open.
3. Return one discriminating case per remaining rule, conflicting requirements and the proportion of feasible rules exercised.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by ISTQB® and the CTFL authors, *Foundation Level Syllabus* v4.0.1 (2024), FL objectives 4.2.3. PDF pages 41.
