# Choose the next acceptance task

Use the [catalog](catalog.md) to open the matching procedure. Prefer an installed companion with the same name. The bundled copy is the fallback. Load only relevant steps. If the task is drafting, leave proposed tests open. Only perform actions the user has authorized.

| Decision or gap | Start here | Hand back to the same tracker |
|---|---|---|
| What must the first release accomplish? | `usm-slice-a-viable-release` then `fspm-plan-functional-acceptance` | Audience, smallest journey, candidate, environment and designated reviewer in the brief |
| What makes the behavior valuable? | `bdd-impact-map` or `bdd-reverse-impact` | Outcome and weakest assumption |
| Which rules are missing? | `bdd-example-map` for one story, `bdd-feature-map` for branches, `bdd-oopsi` for processes | New requirement IDs, counterexamples and decisions |
| Which requirements lack tests? | `istqb-trace` | Register reconciled against source and check IDs |
| Which edge cases matter? | `istqb-risk-analysis`, then `istqb-partitions`, `istqb-boundaries`, `istqb-decision-table` or `istqb-states` | Specific checks with expected effects and coverage denominators |
| How can we automate an example? | `bdd-formulate` then `bdd-ui-scope` or `bdd-api-scope` | Scenario, proof and link to a test in the product repo |
| How do we cover an existing system? | `bdd-journey-map`, `bdd-steel-thread`, `bdd-legacy-docs` | Observations separated from disputed intentions |
| Does it work on the candidate? | `factory-verify`, `istqb-explore` and `istqb-regression` as applicable | Executed action, actual state, version, reviewer, evidence and follow-up |
| Could the agent claim an action it never took? | `aops-evaluate` | A plausible false pass, an allowed alternative and a missing-evidence control |
| Can real users finish? | `nng-user-testing-playbook` | Participant profile, neutral task, success measure, observed assistance and failures. Label unrun sessions as plans |
| What is ready for the owner? | `bdd-release-evidence` and `product-review` | Separate intended scope, checked scope, observed passes and unresolved risk. Never self-approve |
| Did the release help? | `usm-measure-outcomes-after-release` | Outcome versus baseline, observation window and next decision in the brief |

For a complete audit, follow the applicable rows in order. Resolve each named command through the catalog, including specialized procedures for automation, reports and planning. Use one writer for the tracker. If a handoff lacks evidence, keep the corresponding check open or blocked.
