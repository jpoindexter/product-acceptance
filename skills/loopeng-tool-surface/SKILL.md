---
name: loopeng-tool-surface
description: "Reduce confusion among overlapping agent tools."
---

# Reduce confusion among overlapping agent tools

1. Inventory intents, required resources and read or write scope. Pair tools a user request could plausibly confuse and include a no-tool case.
2. Compare a flat list, grouped operations and a short routed list. Test positive and negative descriptions across paraphrases and inspect cases where the right tool was hidden.
3. Return the smallest tool surface preserving required actions, a confusion table and explicit abstention cases. Keep authorization independent of ranking.

Work within existing permissions. Use inert fixtures for unapproved effects. Link findings to the candidate and evidence, and keep unexecuted checks open.

## Source

Original procedure informed by Valenx Press, *The 0→1 Loop Engineering Playbook* (2026 edition), chapter 6, PDF pages 50–54, 60–67, 287.
