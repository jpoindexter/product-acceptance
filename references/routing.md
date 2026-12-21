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

## Focused procedures

| Signal | Select a command | Check |
|---|---|---|
| [BDD](catalog.md#bdd-focused-procedures) | `bdd-table-scope` for transactions versus independent rows, `bdd-step-completion` for a late failure, `bdd-readiness-matrix` for coverage versus readiness | Candidate, rule IDs and pending cases |
| [Model and domain testing](catalog.md#domain-and-model-testing-focused-procedures) | `mst-loop-order` for self-loop permutations, `mst-mixed-corner` for open and closed bounds, `mst-operator-signature` for a suspect comparison | Feasible witness and competing defect |
| [Agreement](catalog.md#ai-evaluation-focused-procedures) | `evals-cohen-kappa` for two nominal raters, `evals-weighted-kappa` for ordered pairs, `evals-fleiss-kappa` for equal panels, `evals-nominal-alpha` for partial nominal panels | Exclusions, class balance and undefined results |
| Retrieval | `evals-precision-at-k`, `evals-recall-at-k`, `evals-mrr` or `evals-ndcg` | Cutoff, missing judgments and duplicates |
| [Agent control](catalog.md#agent-loop-focused-procedures) | Use the [numbered pattern](loop-patterns.md) when given. Select `loopeng-step-cap` for dispatch count, `loopeng-wall-timeout` for elapsed time or `loopeng-goal-exit` for early completion | Ordered events, outstanding work and recovery |

Use [local calculations](calculators.md) when the required observations are available. An empty failure list cannot establish that the log is complete.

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

## Evals for AI Engineers

Select the smallest applicable procedure from the [100-command catalog](catalog.md#evals-for-ai-engineers). For tasks with external effects, begin with `aops-evaluate` to define success, valid alternatives and prohibited changes. Keep ordinary acceptance coverage and BDD examples where the behavior is deterministic. Use these procedures when quality depends on data, repeated model behavior or a grader.

| Question | Start here | Evidence for the tracker |
|---|---|---|
| Why is the AI disappointing users? | `evals-diagnose-gap` then `evals-improvement-loop` | Failure evidence, intervention and held-out comparison |
| What should be measured? | `evals-map-pipeline`, `evals-comparison`, `evals-reference-policy` | Per-stage evidence and absolute or comparative decisions |
| We have few real examples | `evals-trace-sample` or `evals-synthetic-queries` | Provenance, missing slices and test inputs |
| We have traces but no failure taxonomy | `evals-open-code`, `evals-axial-code`, `evals-failure-matrix` | Earliest deviations, definitions and counts |
| Reviewers disagree | `evals-rubric`, `evals-annotation-round`, `evals-agreement`, `evals-alignment-session` | Independent labels, disagreement table and reviewed rule |
| Can we automate this? | `evals-metric-design`, then `evals-code-grader` or `evals-judge-prompt` | Criterion, test fixtures and grader contract |
| Can we trust an LLM grader? | `evals-judge-splits`, `evals-calibrate-judge`, `evals-judge-bias`, `evals-judge-stability` | Independent class counts, false accepts and false rejects |
| What does the judge pass rate mean? | `evals-correct-rate` and `evals-judge-bootstrap` | Raw share, conditional estimate, uncertainty and reasons to withhold |
| Does it forget a correction? | `evals-session-score`, `evals-context-failure`, `evals-memory-lifecycle` | Session verdict, first bad turn and persisted state |
| Is the RAG answer grounded? | `evals-retrieval-stages`, `evals-rank-metrics`, `evals-grounding`, `evals-context-swap` | Missing evidence, ranks and claim support |
| Where did the tool sequence fail? | `evals-transition-heatmap`, then `evals-tool-selection`, `evals-tool-arguments` or `evals-tool-results` | First failing transition and independent effect |
| Did the source reach the model intact? | `evals-image-review`, `evals-long-document` or `evals-pdf-fidelity` | Input as seen and a corrected control |
| Can an update regress? | `evals-golden-set`, `evals-suite-health`, `evals-ci-gate` | Fixed cases, exposure and matched candidate results |
| What changed in production? | `evals-production-sample`, `evals-judge-drift`, `evals-product-divergence` | Fresh sample, anchored comparison and customer outcomes |
| Which cases merit human attention? | `evals-review-queue`, `evals-blind-spots`, `evals-review-handoff` | Sampling purpose and review decisions |
| Is a trace pattern real? | `evals-explore-traces`, `evals-cluster-audit`, `evals-hypothesis-test` | Confirmed cases, controls and remaining confounders |
| Can we improve quality or reduce cost? | `evals-choose-intervention`, `evals-right-size`, `evals-cascade-threshold` | Unseen comparison, savings, errors and fallback |

Carry the same requirement IDs into checks. Use the existing AI area and any applicable DATA, ROLES, AUTOMATE, RECOVER or BUDGET areas. Keep case selection, thresholds, missing labels and costs in the brief. See [worked cases](evals-examples.md). If a trace, grade or reference is unavailable, state what remains unmeasured. These procedures confer no permission to collect data, call hosted models, run live tools or release a build.

## Loop Engineering Playbook

Start from the user’s first unresolved decision. For an unspecified agent, open `loopeng-spec` in the [catalog](catalog.md#loop-engineering-playbook). For a specific numbered pattern, use the [pattern index](loop-patterns.md). Use one tracker and retain prior evidence. An uncertain external effect takes priority over another attempt.

| What is at stake? | Starting command | Decision or proof |
|---|---|---|
| An interrupted write may have succeeded | `loopeng-unknown-write` then `loopeng-state-recovery` | Reconciled outcome, pending effects and safe resume point |
| A job repeats calls or says it finished too soon | `loopeng-cycle-break`, `loopeng-adaptive-limits`, `evals-loop-exit` | Repetition, resource stop and independent success evidence |
| An iterative solution may be unnecessary | `loopeng-loop-fit` then `loopeng-strategy-test` | Baseline versus adaptive behavior |
| The plan changes after new evidence | `loopeng-plan-contract`, `loopeng-replan`, `loopeng-parallel-join` | Dependencies, invalidated work and protected results |
| A tool may commit the wrong change | `loopeng-effect-preview`, `loopeng-safe-effects` | Actor, scope, revision and independent effect |
| Several agents share a queue | `loopeng-team-design`, `loopeng-role-card`, `loopeng-shared-board` | One owner per accepted revision |
| Important instructions disappear over time | `loopeng-landmarks`, `loopeng-memory-ranking` | Retained constraints and corrected facts |
| Humans review too many requests | `loopeng-approval-policy`, `loopeng-approval-fatigue` | Protected decisions and missed exceptions |
| Evaluation results are unstable | `loopeng-flaky-case` then `evals-judge-stability` when needed | Model, tool, fixture or grader variation |
| A dependency fails | `loopeng-recovery-matrix`, `loopeng-breaker`, `loopeng-degradation-map` | Recovery limits and truthful reduced capability |
| Work exceeds its allowance | `loopeng-spend-reserve`, `loopeng-nested-budget` | Committed cost, reservations, final report and stop |
| A deployment changes outcomes | `loopeng-incident-triage`, `loopeng-canary`, `loopeng-stop-switch` | First divergence, containment and recovery evidence |
| A product needs a first trial | `loopeng-agent-mvp`, `loopeng-onboarding`, `loopeng-scale-product` | Scope, observed user comprehension and expansion decision |
| The task is professional practice | `loopeng-practice-plan`, `loopeng-mock-interview`, `loopeng-portfolio-defense` | Practice artifacts only when explicitly relevant |

For a failure in generated content use the [AI evaluation selector](#evals-for-ai-engineers). For actual task success use `aops-evaluate`. For deterministic state coverage start with `istqb-states`. The playbook procedures add controls for execution and recovery. No extra dispatcher is required.

### Framework and template index

Use `loopeng-framework` to decide among LOOP (`loopeng-quality-cycle`), AGENT (`loopeng-action-cycle`), CHAIN (`loopeng-hypothesis-chain`), REFINE (`loopeng-refine`) and SCALE (`loopeng-scale`). Specify whether REFINE targets a deliverable or an evaluation suite.

| Appendix G use case | Procedure |
|---|---|
| 1 · Customer support | `loopeng-support-agent` |
| 2 · Data analysis | `loopeng-analysis-agent` |
| 3 · Content | `loopeng-content-pipeline` |
| 4 · Code review | `loopeng-review-agent` |
| 5 · Scheduling | `loopeng-calendar-agent` |
| 6 · Monitoring | `loopeng-alerts` and `loopeng-launch-incident` |
| 7 · Document intake | `loopeng-document-intake` |
| 8 · Supervision | `loopeng-team-design` and `loopeng-coordination-cost` |

For acceptance work, map each obligation to requirements.csv and affected areas such as AI, AUTOMATE, RECOVER, ROLES, DATA, CONNECT or BUDGET. Record the actor, operation ID, observation, confirmed effect and stop reason. Use the [worked cases](loop-examples.md) to distinguish a safe stop from task completion. Keep all unexecuted cases open.
