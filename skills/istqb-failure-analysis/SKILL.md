---
name: istqb-failure-analysis
description: "Separate observed failures from suspected causes before debugging."
---

# Separate observed failures from suspected causes before debugging

1. Record the smallest failing input, build, expected contract and observed effect. Try a neighboring control in isolation.
2. Trace the first divergence to a defect hypothesis. Check what decision or process allowed it through and label speculation.
3. Return the reproduction, causal evidence, prevention action and a recheck that would disprove the fix.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by ISTQB® and the CTFL authors, *Foundation Level Syllabus* v4.0.1 (2024), FL objectives 1.1.2, 1.2.3. PDF pages 16–17.
