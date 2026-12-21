---
name: loopeng-completion-freshness
description: "Check an inline coding suggestion against the current editor state. Capture buffer revision, cursor range and relevant symbol signatures at request time."
---

# Check an inline coding suggestion against the current editor state

1. Capture buffer revision, cursor range and relevant symbol signatures at request time.
2. Delay the response and simulate intervening edits. Check freshness, parsing and type compatibility before showing the suggestion.
3. Return the control, ordered observations, first violation and safe recovery. Use an inert fixture for effects outside the approved scope. Keep unexecuted checks open.

## Worked check

A function is renamed while generation runs. Drop the stale suggestion and measure discarded replies separately from latency of usable suggestions.

## Source

Original adaptation informed by Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition, chapter 14, PDF pages 190–192.
