---
name: istqb-pipeline
description: "Plan DevOps feedback stages for automated testing."
---

# Plan DevOps feedback stages for automated testing

1. Measure runtime, failure impact, environmental dependencies and reproducibility per suite.
2. Place quick deterministic checks near commits, integration checks at assembly and slower production-like checks at a suitable gate.
3. Return stages, artifacts, failure routing and a policy for flaky results. A retry must retain the first failure.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by ISTQB® and the CTFL authors, *Foundation Level Syllabus* v4.0.1 (2024), FL objectives 2.1.4. PDF pages 26–27.
