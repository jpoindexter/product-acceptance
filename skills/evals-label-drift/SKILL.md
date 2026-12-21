---
name: evals-label-drift
description: "Check whether human evaluation standards change over time."
---

# Check whether human evaluation standards change over time

1. Reserve stable anchor traces spanning both labels and difficult boundaries. Preserve the original evidence and rubric version.
2. Have reviewers relabel anchors blind to old decisions. Compare changes by criterion and separate intentional policy shifts from inconsistent interpretation.
3. Return a drift table, affected label versions and a targeted relabeling decision. Keep historical labels reproducible.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 4, PDF pages 86–89, 174–175.
