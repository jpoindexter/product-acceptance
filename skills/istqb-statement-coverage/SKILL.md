---
name: istqb-statement-coverage
description: "Locate unexecuted statements and design targeted checks."
---

# Locate unexecuted statements and design targeted checks

1. Pin build, instrumentation scope and executable statement count. Collect coverage for the relevant suite.
2. For each uncovered block find the input and prerequisites that reach it. Pair execution with an observable assertion.
3. Report unique executed statements over executable statements, exclusions and decisions whose alternatives still remain untested.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by ISTQB® and the CTFL authors, *Foundation Level Syllabus* v4.0.1 (2024), FL objectives 4.3.1. PDF pages 42–43.
