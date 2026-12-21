---
name: loopeng-tool-fixtures
description: "Test a tool contract independently of model selection."
---

# Test a tool contract independently of model selection

1. Define inputs, required fields, range limits and stable success, empty and failure envelopes. Identify which errors the caller can repair.
2. Exercise a valid result, malformed input, boundary values, unavailable service and invalid provider output on local doubles. Ensure validation failures make no downstream calls.
3. Return a fixture matrix with expected typed results, retry guidance and side-effect assertions. Preserve error and empty as separate outcomes.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 6, PDF pages 50–53, 60–62, 66–67, 287.
