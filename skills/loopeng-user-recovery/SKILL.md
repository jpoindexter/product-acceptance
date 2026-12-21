---
name: loopeng-user-recovery
description: "Check that users can recover from an agent failure without repeating work."
---

# Check that users can recover from an agent failure without repeating work

1. List failures before execution, after partial work and after an uncertain external action. Identify the last saved user input and what is known to have changed.
2. For each case show a plain-language explanation, retained work and a safe next action. Exercise resume, handoff and a second attempt on a mock.
3. Return the user-visible state and support evidence per failure. Never promise an automatic retry that is not scheduled or expose raw infrastructure details.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 18, PDF pages 239–243, 298–299.
