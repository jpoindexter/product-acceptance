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

## Modern Software Testing Techniques

Use the [MST catalog](catalog.md#modern-software-testing-techniques) for exact commands. Pick the procedure for the unresolved decision. Continue using the same acceptance register. The [examples](modern-examples.md) show how to turn cases into observations.

| Need | Choose | Return |
|---|---|---|
| A basic set of states, ordered limits or rule combinations | Start with `istqb-states`, `istqb-boundaries` or `istqb-decision-table` | First-pass cases |
| A workflow changes depending on earlier actions | `mst-choose-model` for model type, `mst-select-states` for abstraction, `mst-action-state` for labeled sequences | Action, response, resulting state and proof |
| Repeated actions may affect a later exit | `mst-all-transition-plus` for self-loops, `mst-arrival-probe` for hidden state, `mst-history-replay` for undo | Reachable sequences and uncovered exits |
| The product has no runnable interface yet | `mst-two-phase-model` followed later by `mst-adapt-model` | Abstract scenarios and pending bindings |
| A decision has a numerical threshold | `mst-domain-scope`, then `mst-four-point` for ordered comparisons or `mst-equality-probes` for equality and flags | Precision, boundary examples and expected effects |
| Several conditions decide a result | `mst-two-clause`, `mst-compound-predicate` or `mst-range-box` | Independent witnesses for each decision |
| Multiple rules interact | `mst-odt-rules` for a policy table, `mst-odt-boundaries` for several borders, `mst-merge-cases` for safe reduction | Cases and preserved rule obligations |
| Data and prior actions interact | `mst-state-domains` | Reachable values by path and missing threshold probes |
| Too many input combinations | `mst-t-wise` for feasible tuples or `mst-diff-pair` for partner diversity | Matrix and uncovered combinations |
| Passing tests may miss a plausible mistake | `mst-mutation-audit` for a suite or `mst-predicate-mutants` for a rule | Faults distinguished, survivors and assumptions |
| A failure is hard to reproduce | `mst-reduce-path` for action history, `mst-delta-debug` for large inputs or `mst-flaky-window` for timing | Minimal observed reproducer and passing control |

Map new checks to the source IDs in requirements.csv. Describe precise values and starting state in given, the trigger in action, the observable consequence in expected and the independent observation in proof. Keep paths and coverage calculations in the brief or a linked local file if one row would obscure the evidence. Keep unexecuted cases open. Test generation does not grant permission to run a system, alter shared data, send records to an external tool or approve a release.
