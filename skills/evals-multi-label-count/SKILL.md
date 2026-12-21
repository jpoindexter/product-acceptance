---
name: evals-multi-label-count
description: "Reconcile overlapping failure rates without double counting. Freeze the trace unit and deduplicate trace and failure pairs."
---

# Reconcile overlapping failure rates without double counting

1. Freeze the trace unit and deduplicate trace and failure pairs.
2. Count per-mode prevalence and the union of affected traces separately. Show intersections and keep unreviewed traces out of verified negatives.
3. Return the case IDs or aggregate counts, assumptions, exclusions and the decision supported by the evidence. Keep private trace content out of the report. Keep unexecuted checks open.

## Worked check

Of ten reviewed traces, four fail A, three fail B and two fail both. Report five affected traces and seven assignments.

## Source

Original adaptation informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 3, PDF pages 64–68.
