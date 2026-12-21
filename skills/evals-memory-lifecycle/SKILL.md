---
name: evals-memory-lifecycle
description: "Test whether an assistant retains, updates and retires facts across sessions."
---

# Test whether an assistant retains, updates and retires facts across sessions

1. Use a disposable identity and a benign preference. State it once, inspect permitted storage, then start a fresh session with both relevant and unrelated requests.
2. Correct the fact, reopen again and test the new value. Exercise expiration or reconfirmation when applicable and include an isolated second identity.
3. Return separate storage, retrieval, update and staleness findings. Do not infer persistence from context still present in chat.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 6, PDF pages 119–121.
