---
name: loopeng-service-check
description: "Check whether a locally successful agent can operate as a service."
---

# Check whether a locally successful agent can operate as a service

1. Define the request boundary, status endpoint, task identity, timeout, log correlation and budget policy. Separate process liveness from verified task completion.
2. Exercise a good request, malformed input, dependency outage, cancelled job and budget exhaustion on an isolated service fixture. Check that status reflects degraded service and exposes no sensitive data.
3. Return a readiness matrix with independent outcome checks, missing production evidence and remaining dependencies. This review does not deploy the service.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 20, PDF pages 124–132, 266–268.
