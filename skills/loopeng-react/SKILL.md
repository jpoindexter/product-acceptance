---
name: loopeng-react
description: "Specify a ReAct loop with verifiable observations."
---

# Specify a ReAct loop with verifiable observations

1. Define the task, tool set, observable request format, validation rules and effect limits. Keep private model reasoning out of traces.
2. Use a stub to alternate one eligible action with its recorded result. Test an empty result, malformed request, rejected call, delayed reply and a valid finish.
3. Return the transition trace, stop reason and independent completion check. Missing observations must lead to a bounded alternative or an explicit partial outcome.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 4, PDF pages 30–40.
