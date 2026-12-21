---
name: evals-context-swap
description: "Check whether answers depend on retrieved evidence."
---

# Check whether answers depend on retrieved evidence

1. Choose a synthetic fact with a known answer and freeze the question and generator. Save the original supplied context.
2. Replace that evidence with unrelated text, then with a controlled changed fact. Specify when to abstain and when the answer should change. Repeat with the original context as control.
3. Return claim-level changes and citation behavior. Investigate unchanged answers for cached state or prior knowledge before attributing the cause.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 7, PDF pages 142–144.
