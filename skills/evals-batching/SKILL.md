---
name: evals-batching
description: "Evaluate batching for offline AI work."
---

# Evaluate batching for offline AI work

1. Separate delay-tolerant calls from interactive dependencies. Record item identity, deadline, baseline spend and retry rules.
2. Compare individual and batched processing on matched inputs. Reconcile results by ID, including out-of-order returns, missing items and partial failures.
3. Return overall completion time, per-item cost, quality and retry exposure. Reject savings that depend on dropping failed or late items.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 12, PDF pages 212–213.
