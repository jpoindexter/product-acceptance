---
name: istqb-states
description: "Generate state-transition tests for cancellation, retry and illegal actions."
---

# Generate state-transition tests for cancellation, retry and illegal actions

1. Build a state-by-event table including guards, side effects, forbidden events and final states.
2. Choose state, valid-transition or all-transition coverage. Construct reachable sequences from reset. Attempt one invalid transition per negative case and check protected state.
3. Return sequences with expected effects at each step and separate counts for states visited, valid edges taken and rejected events attempted.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by ISTQB® and the CTFL authors, *Foundation Level Syllabus* v4.0.1 (2024), FL objectives 4.2.4. PDF pages 41–42.
