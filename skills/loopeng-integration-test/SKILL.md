---
name: loopeng-integration-test
description: "Separate agent logic tests from connector compatibility and live quality."
---

# Separate agent logic tests from connector compatibility and live quality

1. Specify the boundary contract, required identity, rate limits and data formats. Include a previously unseen field shape or missing permission.
2. Map logic checks to recorded fixtures, compatibility to an authorized staging test and field quality to permitted sampled evidence. Test disagreement between layers.
3. Return a coverage table with environment, evidence and next check for each claim. Mark unavailable environments untested and prohibit accidental production writes.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 16, PDF pages 217–222, 316.
