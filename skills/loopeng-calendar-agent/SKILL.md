---
name: loopeng-calendar-agent
description: "Test a scheduling agent against conflicts and stale availability."
---

# Test a scheduling agent against conflicts and stale availability

1. Prepare mock calendars with explicit time zones, event duration, buffers, preferences and required attendees. Distinguish available from unknown.
2. Exercise an ambiguous local time, a free slot that becomes busy, refusal and duplicate confirmation. Recheck availability and scope before the simulated write.
3. Return candidate instants, rejection reasons and a readback showing exactly one authorized event or none. Keep proposed times distinct from booked meetings.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), appendix G, PDF pages 324–326.
