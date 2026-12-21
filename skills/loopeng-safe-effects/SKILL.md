---
name: loopeng-safe-effects
description: "Audit execution boundaries for agents with write access."
---

# Audit execution boundaries for agents with write access

1. Map authorized actor, resource, path and effect to a host-enforced capability. Identify what must stay isolated and which evidence can safely be logged.
2. Use inert fixtures for in-scope, out-of-scope, expired, repeated and uncertain actions. Verify the host rejects impermissible operations even if the model proposes them.
3. Return attempted versus committed effects, duplicate protections and gaps in enforcement. Never rely on prompt wording alone to protect a real system.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 12, PDF pages 38–39, 152–158, 287–288, 295.
