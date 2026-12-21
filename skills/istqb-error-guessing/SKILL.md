---
name: istqb-error-guessing
description: "Predict likely faults from incidents and implementation habits."
---

# Predict likely faults from incidents and implementation habits

1. Collect analogous failures, risky assumptions and recently modified boundaries.
2. For each hypothesized mistake design an input that distinguishes it from correct behavior, plus a nearby control.
3. Return a ranked fault checklist with expected symptom, reproduction and contrary observation.

Work within the authorized scope. Keep proposed checks separate from observed results and link any evidence to the specific version tested.

## Source

Original workflow informed by ISTQB® and the CTFL authors, *Foundation Level Syllabus* v4.0.1 (2024), FL objectives 4.4.1. PDF pages 43–44.
