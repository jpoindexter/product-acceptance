---
name: loopeng-tool-health
description: "Detect tool misrouting, rate pressure and unavailable dependencies."
---

# Detect tool misrouting, rate pressure and unavailable dependencies

1. Record eligible requests, selections, valid results, throttles, retries, latency and downstream use per operation. Separate empty successes from outages.
2. Compare recent rates to a comparable baseline. Test an unavailable required tool, a missing optional tool and a rate-limited service. Include a safe availability check before costly work.
3. Return a tool health report with denominators, backoff policy and fallback coverage. A successful health probe does not establish that the real operation works.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 6, PDF pages 60–66, 129–133, 287–288.
