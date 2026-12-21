---
name: istqb-branch-coverage
description: "Expose untested branches and loop exits."
---

# Expose untested branches and loop exits

1. Sketch control flow with outgoing edges, including fall-through, exceptional exits and loop continuation.
2. Choose inputs reaching missing edges. Try zero, one and several iterations where supported. Verify resulting data or side effects.
3. Return traversed edges over in-scope edges and unreachable justifications. Distinguish edge coverage from all paths or condition combinations.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by ISTQB® and the CTFL authors, *Foundation Level Syllabus* v4.0.1 (2024), FL objectives 4.3.2. PDF pages 43.
