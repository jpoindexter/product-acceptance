---
name: evals-shadow-scoring
description: "Validate an evaluator on production-like traces before gating. Run a proposed evaluator offline on permitted records without affecting decisions."
---

# Validate an evaluator on production-like traces before gating

1. Run a proposed evaluator offline on permitted records without affecting decisions.
2. Compare with the incumbent on identical IDs and review disagreements, latency and unavailable scores by slice.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

Ten timeout cases vanish from the new score. Include them in a coverage report and block promotion until their handling is defined.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 9, PDF pages 167–172.
