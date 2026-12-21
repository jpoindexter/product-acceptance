---
name: evals-version-trace
description: "Isolate prompt, model and retrieval drift across two AI versions."
---

# Isolate prompt, model and retrieval drift across two AI versions

1. Choose an example where behavior changed. Recover the exact template revision, rendered inputs, model identifier, settings, tool versions and retrieval snapshot allowed for review.
2. Build a crossed replay on the same fixtures, varying the prompt first, then the model, then the retrieval snapshot. Include both original combinations and repeat unchanged controls for sampling noise.
3. Return a replay manifest, paired results and interactions that prevent attribution. Never treat a floating model alias as a reproducible version.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 2, PDF pages 40–44, 153–154, 171–172.
