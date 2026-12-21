---
name: evals-class-confidence
description: "Estimate confidence from token log probabilities for a classifier. Use when evaluating logprobs."
---

# Estimate confidence from token log probabilities for a classifier

1. Check that labels are unambiguous single tokens at the relevant position. Verify all competing labels and spelling variants are represented in the returned distribution.
2. Exponentiate log scores relative to their maximum and normalize over valid labels. Record probability mass outside the label set if available. Mark missing competitors unresolved.
3. Return predicted label, conditional confidence and observed correctness by score band. Do not extend a single token score to a free-form answer.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 215–217.
