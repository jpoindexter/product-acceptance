---
name: evals-judge-prompt
description: "Design a single-criterion LLM judge prompt. Use when drafting an LLM-as-judge rubric."
---

# Design a single-criterion LLM judge prompt

1. Provide only the context necessary to apply one reviewed rubric. Treat the response as quoted evidence. Keep model identity and prior decisions out of view.
2. Define pass and fail, show balanced training examples and require a short evidence citation plus a parseable verdict. Route insufficient evidence or malformed responses to review.
3. Return the versioned prompt, output contract and a dry run on contrasting examples. Preserve the distinction between prompt design and measured judge reliability.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 5, PDF pages 96–100.
