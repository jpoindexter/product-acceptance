---
name: bdd-cast-resolution
description: "Resolve actor names and pronouns on a Screenplay stage. Build a scenario-local cast and bind names to actors with explicit abilities."
---

# Resolve actor names and pronouns on a Screenplay stage

1. Build a scenario-local cast and bind names to actors with explicit abilities.
2. Record the current actor after every step. Reject unclear pronouns and clear the cast during teardown.
3. Return the minimal scenario or binding, its expected observation and a failure control. Link the rule and candidate to any actual result. Keep unexecuted checks open.

## Worked check

An approver follows a requester in one scenario. Confirm the next action uses the approver’s permissions and a new scenario cannot inherit either actor.

## Source

Original adaptation informed by John Ferguson Smart and Jan Molak, *BDD in Action*, second edition, chapter 12, PDF pages 365–368.
