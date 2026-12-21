---
name: istqb-baseline
description: "Make a test result reproducible across configuration changes."
---

# Make a test result reproducible across configuration changes

1. Identify versions of requirements, binary, tests, fixtures, flags and dependencies without recording secrets.
2. Associate each run with an immutable baseline and compare it to the target release. Identify invalidated results after change.
3. Return a replay manifest, mismatches and specific cases requiring new evidence.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by ISTQB® and the CTFL authors, *Foundation Level Syllabus* v4.0.1 (2024), FL objectives 5.4.1. PDF pages 56.
