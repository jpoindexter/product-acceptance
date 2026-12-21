---
name: evals-synthetic-queries
description: "Bootstrap realistic test inputs when production traces are scarce. Use for Synthetic data generation."
---

# Bootstrap realistic test inputs when production traces are scarce

1. Derive independent dimensions from the product such as goal, user situation and complication. Seed plausible combinations manually and mark impossible ones.
2. Draft varied requests from those combinations without exposing the desired answer. Include ordinary, ambiguous and difficult cases. Reject unnatural, redundant or unsupported prompts.
3. Return the tuple, query, provenance and intended coverage per case. Keep generated inputs separate from recorded traces and compare them to real traffic when available.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 3, PDF pages 56–59, 66–67.
