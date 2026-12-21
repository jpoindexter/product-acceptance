---
name: evals-context-enrichment
description: "Check whether adding document context improves retrieval of isolated fragments."
---

# Check whether adding document context improves retrieval of isolated fragments

1. Choose fragments whose meaning depends on a heading, entity or parent section. Keep original spans as reference IDs.
2. Compare plain chunks with the same chunks prefixed by verified document metadata. Include competing headings and measure actual evidence delivered at equal token budget.
3. Return rank and answer differences plus any misleading added context. Prefer the original span for proof and mark generated descriptions as auxiliary.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 139–142.
