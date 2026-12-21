---
name: loopeng-breaker
description: "Test circuit breakers and degraded service under dependency failure."
---

# Test circuit breakers and degraded service under dependency failure

1. Define failure thresholds, isolation scope, cooldown and a harmless health probe. Specify which reduced result is still useful.
2. Simulate a burst of timeouts, an open circuit, a failed probe and controlled recovery. Check that concurrent callers cannot all probe at once.
3. Return the state trace, suppressed calls and fallback behavior. Label stale or incomplete data and require fresh evidence before restoring normal behavior.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 12, PDF pages 146–154, 158–160, 287–288.
