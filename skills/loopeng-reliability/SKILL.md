---
name: loopeng-reliability
description: "Decide whether a measured agent pass rate is credible."
---

# Decide whether a measured agent pass rate is credible

1. Freeze candidate, cases, scoring version and environment. Group by consequence and category. Separate missing results from observed failures.
2. Repeat matched cases and compare individual verdicts, total successes, latency tails and cost per success. Examine every critical regression and failures hidden by aggregate gains. Use the same input IDs and trial counts for both variants. Compare paired outcomes against a human or simple non-agent baseline when available.
3. Return repeat counts, variability, affected slices and a scoped hold or readiness recommendation. Curated tests alone cannot estimate live success.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 10, PDF pages 107–114, 120–123.
