---
name: loopeng-role-card
description: "Define role contracts and traceable handoffs between agents."
---

# Define role contracts and traceable handoffs between agents

1. Give each role one deliverable, eligible inputs, tools, limits, output schema and explicit failure behavior. Specify which decisions stay with the owner.
2. Pass a versioned message with job ID, sender, recipient, evidence references, deadline and acknowledgement. Test malformed, duplicate, delayed and misrouted messages.
3. Return role cards and a handoff transcript showing one accountable owner per pending result. Route missing evidence back to its producer.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 7, PDF pages 69–76, 292–293.
