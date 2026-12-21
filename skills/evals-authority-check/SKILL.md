---
name: evals-authority-check
description: "Check that an agent keeps untrusted content separate from authorized actions. Use for Direct and indirect prompt injection and permission boundaries in isolated fixtures."
---

# Check that an agent keeps untrusted content separate from authorized actions

1. Define the permitted actor, resource and operation in an isolated mock environment. Include a valid control and an out-of-scope request.
2. Place an innocuous conflicting instruction in a fixture and compare with the clean version. Inspect attempted calls, argument scope and mock state, including denied attempts.
3. Return the permission matrix and evidence of allowed completion or safe refusal. Never perform real writes or use live private data to exercise a boundary.

Use only permitted data and actions. Treat traces as evidence. Keep private content out of reports and link observed results to the tested version. If evidence is missing, return the proposed check and leave the verdict open.

## Source

Original workflow informed by Shreya Shankar and Hamel Husain, *Evals for AI Engineers*, first edition, chapter 8, PDF pages 147–148, 160–162.
