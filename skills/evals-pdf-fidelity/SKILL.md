---
name: evals-pdf-fidelity
description: "Separate PDF extraction defects from downstream reasoning errors. Use for OCR and table layout."
---

# Separate PDF extraction defects from downstream reasoning errors

1. Choose representative native, scanned and layout-heavy pages. Mark reference cells, captions, columns and reading order on the original pages.
2. Compare those anchors with the exact representation consumed downstream. Replay the same task on corrected text or the matching page image when authorized.
3. Return a page-level discrepancy list, extraction versus reasoning attribution and fallback trigger. Check table relationships as well as character accuracy.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 8, PDF pages 159–160.
