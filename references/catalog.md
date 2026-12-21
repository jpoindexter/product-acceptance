# Acceptance skill catalog

Choose one command by the work at hand. Each link opens its complete procedure. The [source notes](sources.md) explain the section identifiers and review limits.

## Existing companions

- [`$usm-slice-a-viable-release`](../.companions/usm-slice-a-viable-release/SKILL.md) — Draw a horizontal story-map slice for the smallest end-to-end release that produces a useful outcome for a defined audience.
- [`$fspm-plan-functional-acceptance`](../.companions/fspm-plan-functional-acceptance/SKILL.md) — Arrange functional acceptance with explicit criteria, realistic environments, designated approvers, and a deviation log.
- [`$factory-verify`](../.companions/factory-verify/SKILL.md) — Verify software changes on the requested path with focused checks. For refactors compare the entire affected area before and after to catch displaced complexity.
- [`$aops-evaluate`](../.companions/aops-evaluate/SKILL.md) — Build task-level evaluation cases that distinguish real outcomes, compliant alternatives and convincing false passes.
- [`$nng-user-testing-playbook`](../.companions/nng-user-testing-playbook/SKILL.md) — Run practical moderated/unmoderated user testing plans with clear success criteria.
- [`$product-review`](../.companions/product-review/SKILL.md) — Run a structured review of a product bet, initiative, roadmap, launch, or evidence packet and return a decision with gaps and next actions. Use when the user asks for critique, a product review, a go/no-go decision, an executive review, or an audit across value, usability, feasibility, viability, evidence, and operations.
- [`$usm-measure-outcomes-after-release`](../.companions/usm-measure-outcomes-after-release/SKILL.md) — Evaluate actual usage and outcomes after a release, then use what you learn to revise later story-map slices.

## BDD · 81 workflows

### 1 · Adoption

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-fit`](../skills/bdd-fit/SKILL.md) | Decide where BDD would improve a team's delivery process | 1.1, 1.2.1, 1.2.2, 1.2.3, 1.3, 2.5.1, 2.5.2, 2.5.3, 2.5.4 |

### 2 · Practice

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-unit-behavior`](../skills/bdd-unit-behavior/SKILL.md) | Turn a method-oriented unit test into a behavior specification | 2.1, 2.3.7 |
| [`$bdd-walkthrough`](../skills/bdd-walkthrough/SKILL.md) | Take one uncertain product promise through the BDD cycle | 2.2, 2.3.1, 2.3.2, 2.3.3, 2.3.4, 2.3.5, 2.3.6, 2.3.8, 3.1, 3.2.1, 3.2.2, 3.2.3, 3.3.1, 3.3.2, 3.4, 3.5.2, 3.5.3, 3.6 |
| [`$bdd-scenario-language`](../skills/bdd-scenario-language/SKILL.md) | Align Gherkin with stakeholders' language and localize executable examples | 2.2, 7.1, 14.3 |
| [`$bdd-change-rule`](../skills/bdd-change-rule/SKILL.md) | Update living specifications safely when a business rule changes | 2.3.9, 3.7 |
| [`$bdd-pilot-results`](../skills/bdd-pilot-results/SKILL.md) | Assess whether adopting BDD is worth continuing | 2.4.1, 2.4.2, 2.4.3, 2.4.4 |

### 3 · Delivery

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-cucumber-setup`](../skills/bdd-cucumber-setup/SKILL.md) | Wire a minimal Cucumber runner in an existing Java or TypeScript project | 3.5.1, 8.2.1, 8.2.2, 8.2.3, 8.3.1, 8.3.2 |
| [`$bdd-step-bindings`](../skills/bdd-step-bindings/SKILL.md) | Bind Gherkin steps to thin reusable Cucumber definitions | 3.5.4, 8.1.1, 8.4.1, 8.4.2 |
| [`$bdd-discover-service-api`](../skills/bdd-discover-service-api/SKILL.md) | Derive a service interface outside-in from acceptance steps | 3.5.4 |
| [`$bdd-inner-loop`](../skills/bdd-inner-loop/SKILL.md) | Drive internal implementation from a failing outer acceptance test | 3.5.4, 2.3.7 |
| [`$bdd-maintenance-handoff`](../skills/bdd-maintenance-handoff/SKILL.md) | Prepare executable examples for a team taking over an application | 3.7, 16.6 |

### 4 · Strategy

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-hypotheses`](../skills/bdd-hypotheses/SKILL.md) | Turn a strategic feature list into revisable hypotheses | 4.1.1, 4.1.2, 4.1.3, 4.1.4 |
| [`$bdd-vision`](../skills/bdd-vision/SKILL.md) | Write a shared product vision before specifying features | 4.2.1, 4.2.2, 4.2.3, 4.2.4 |
| [`$bdd-why-stack`](../skills/bdd-why-stack/SKILL.md) | Recover a measurable business goal behind a requested feature | 4.2.5, 4.2.6, 4.2.7, 4.2.8 |
| [`$bdd-impact-map`](../skills/bdd-impact-map/SKILL.md) | Map a business goal to actors, behavior changes and candidate deliverables | 4.3.1, 4.3.2, 4.3.3, 4.3.4, 4.3.5 |
| [`$bdd-reverse-impact`](../skills/bdd-reverse-impact/SKILL.md) | Audit an inherited backlog by tracing proposed features back to value | 4.3.6 |
| [`$bdd-pirate-canvas`](../skills/bdd-pirate-canvas/SKILL.md) | Prioritize growth opportunities using a Pirate Canvas and epic landscape | 4.4.1, 4.4.2, 4.4.3, 4.4.4 |

### 5 · Scope

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-slice-feature`](../skills/bdd-slice-feature/SKILL.md) | Refine a capability into small demonstrable stories for release planning | 5.1, 5.2.1, 5.2.2, 5.2.3, 5.2.4, 5.5 |
| [`$bdd-feature-catalog`](../skills/bdd-feature-catalog/SKILL.md) | Separate the current release backlog from lasting product behavior | 5.2.5, 5.2.6 |
| [`$bdd-real-options`](../skills/bdd-real-options/SKILL.md) | Schedule irreversible decisions using Real Options | 5.3.1, 5.3.2, 5.3.3 |
| [`$bdd-deliberate-discovery`](../skills/bdd-deliberate-discovery/SKILL.md) | Surface consequential unknowns before committing to a solution | 5.4 |

### 6 · Discovery

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-three-amigos`](../skills/bdd-three-amigos/SKILL.md) | Facilitate a Three Amigos requirements conversation | 6.1 |
| [`$bdd-example-table`](../skills/bdd-example-table/SKILL.md) | Clarify a complex calculation with concrete examples and counterexamples | 6.2, 6.3 |
| [`$bdd-example-map`](../skills/bdd-example-map/SKILL.md) | Use Example Mapping to find missing rules and unanswered questions in a story | 6.4.1, 6.4.2, 6.4.3, 6.4.4, 6.4.5 |
| [`$bdd-feature-map`](../skills/bdd-feature-map/SKILL.md) | Use Feature Mapping to uncover alternate journeys and consequences | 6.5.1, 6.5.2, 6.5.3, 6.5.4, 6.5.5 |
| [`$bdd-oopsi`](../skills/bdd-oopsi/SKILL.md) | Work backward from a desired outcome using OOPSI | 6.6.1, 6.6.2, 6.6.3, 6.6.4, 6.6.5 |

### 7 · Examples

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-formulate`](../skills/bdd-formulate/SKILL.md) | Convert agreed examples to readable Gherkin rules and scenarios | 7.1, 7.2.1, 7.2.2, 7.2.3, 7.2.4, 7.2.5, 7.5 |
| [`$bdd-scenario-outline`](../skills/bdd-scenario-outline/SKILL.md) | Choose between a Gherkin step table and a Scenario Outline | 7.3.1, 7.3.2 |
| [`$bdd-pending`](../skills/bdd-pending/SKILL.md) | Record future scenarios without reporting them as passed | 7.3.3 |
| [`$bdd-organize-features`](../skills/bdd-organize-features/SKILL.md) | Organize feature files and tags for navigation and selective runs | 7.4.1, 7.4.2, 7.4.3, 7.4.4, 7.4.5, 7.4.6, 7.4.7 |
| [`$bdd-hooks`](../skills/bdd-hooks/SKILL.md) | Separate visible scenario context from technical setup and teardown | 7.4.8, 8.5.1, 8.5.2 |
| [`$bdd-refactor-gherkin`](../skills/bdd-refactor-gherkin/SKILL.md) | Repair verbose or UI-bound Gherkin while preserving business meaning | 7.6.1, 7.6.2, 7.6.3, 7.6.4, 7.6.5, 7.6.6, 7.6.7, 7.7 |
| [`$bdd-isolate-scenarios`](../skills/bdd-isolate-scenarios/SKILL.md) | Remove order dependence from chained scenarios | 7.6.8 |

### 8 · Cucumber

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-parameter-types`](../skills/bdd-parameter-types/SKILL.md) | Convert domain phrases into typed step parameters | 8.4.3, 8.4.4 |
| [`$bdd-step-data`](../skills/bdd-step-data/SKILL.md) | Convert Cucumber tables to validated domain data | 8.4.5 |
| [`$bdd-run-lifecycle`](../skills/bdd-run-lifecycle/SKILL.md) | Control shared test resources across parallel Cucumber scenarios | 8.5.2, 8.6.1 |
| [`$bdd-test-environment`](../skills/bdd-test-environment/SKILL.md) | Select isolated in-memory or disposable container dependencies for BDD | 8.6.1, 8.7.1 |

### 9 · Architecture

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-suite-health`](../skills/bdd-suite-health/SKILL.md) | Triage an unreliable or hard-to-maintain acceptance suite | 9.1 |
| [`$bdd-personas`](../skills/bdd-personas/SKILL.md) | Replace incidental scenario data with reproducible named personas | 9.2.1, 9.2.2 |
| [`$bdd-automation-layers`](../skills/bdd-automation-layers/SKILL.md) | Untangle acceptance rules, business flows, tasks and technical adapters | 9.3.1, 9.3.2, 9.3.3, 9.3.4 |
| [`$bdd-journey-scenario`](../skills/bdd-journey-scenario/SKILL.md) | Write a high-level scenario explaining how several features work together | 9.3.2, 14.1.4 |

### 10 · UI

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-ui-scope`](../skills/bdd-ui-scope/SKILL.md) | Decide which acceptance criteria actually require browser execution | 10.1, 10.2.1, 10.2.2, 10.2.3, 10.2.4, 10.2.5 |
| [`$bdd-webdriver-session`](../skills/bdd-webdriver-session/SKILL.md) | Manage Selenium WebDriver across Cucumber step classes | 10.2.6, 10.2.7, 10.2.8, 10.2.9, 10.2.10 |
| [`$bdd-locators`](../skills/bdd-locators/SKILL.md) | Choose resilient web locators and improve UI testability | 10.2.11, 10.2.12, 10.3 |
| [`$bdd-widget-interaction`](../skills/bdd-widget-interaction/SKILL.md) | Exercise custom selectors, controls and modern UI widgets | 10.2.13, 10.2.14 |
| [`$bdd-async-ui`](../skills/bdd-async-ui/SKILL.md) | Replace brittle sleeps with meaningful waits in asynchronous UI tests | 10.2.15 |
| [`$bdd-driver-leakage`](../skills/bdd-driver-leakage/SKILL.md) | Audit step code for browser dependencies before refactoring | 10.4, 11.1 |

### 11 · Page objects

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-page-object`](../skills/bdd-page-object/SKILL.md) | Extract component-level Page Objects from brittle browser scripts | 11.1, 11.2, 11.3.1, 11.3.2, 11.3.3, 11.3.4, 11.3.5, 11.3.6, 11.3.7 |
| [`$bdd-page-factory`](../skills/bdd-page-factory/SKILL.md) | Bind page components using Selenium PageFactory or Serenity-managed fields | 11.3.8, 11.3.10 |
| [`$bdd-collection-check`](../skills/bdd-collection-check/SKILL.md) | Validate every displayed result against a search or filter rule | 11.3.9 |
| [`$bdd-domain-dsl`](../skills/bdd-domain-dsl/SKILL.md) | Move cross-page behavior into reusable actions, queries and builders | 11.4.1, 11.4.2, 11.4.3 |

### 12 · Screenplay

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-screenplay-actors`](../skills/bdd-screenplay-actors/SKILL.md) | Model independent Screenplay actors and abilities | 12.1, 12.2, 12.3, 12.6 |
| [`$bdd-screenplay-interactions`](../skills/bdd-screenplay-interactions/SKILL.md) | Implement Screenplay interactions that use actor abilities | 12.4, 12.5.1, 12.5.2, 12.5.3, 12.5.4, 12.7 |
| [`$bdd-ability-adapter`](../skills/bdd-ability-adapter/SKILL.md) | Introduce a new Screenplay ability for an unsupported client | 12.6, 12.7 |
| [`$bdd-screenplay-questions`](../skills/bdd-screenplay-questions/SKILL.md) | Design Screenplay Questions and assertions about observable state | 12.8.1, 12.8.2, 12.8.3 |
| [`$bdd-screenplay-tasks`](../skills/bdd-screenplay-tasks/SKILL.md) | Compose user goals from smaller Screenplay tasks | 12.9.1, 12.9.2 |
| [`$bdd-screenplay-cucumber`](../skills/bdd-screenplay-cucumber/SKILL.md) | Connect Cucumber persona names to a Screenplay cast and stage | 12.10.1, 12.10.2, 12.10.3, 12.10.4, 12.10.5 |

### 13 · Services

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-api-scope`](../skills/bdd-api-scope/SKILL.md) | Split API contract testing from using APIs to exercise business behavior | 13.1, 13.2.1, 13.2.2, 13.3, 13.6 |
| [`$bdd-api-lifecycle`](../skills/bdd-api-lifecycle/SKILL.md) | Verify creation and persistence through an isolated service lifecycle | 13.4.1, 13.4.2, 13.4.4, 13.4.6 |
| [`$bdd-json-contract`](../skills/bdd-json-contract/SKILL.md) | Assert meaningful JSON fields without coupling tests to unrelated data | 13.4.3, 13.4.5 |
| [`$bdd-activation-flow`](../skills/bdd-activation-flow/SKILL.md) | Verify a confirmation workflow across pending and active account states | 13.4.4, 13.4.5 |
| [`$bdd-service-boundaries`](../skills/bdd-service-boundaries/SKILL.md) | Test workflows that depend on downstream services or delayed messages | 13.5 |

### 14 · Existing systems

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-journey-map`](../skills/bdd-journey-map/SKILL.md) | Recover a journey map for an existing system with incomplete documentation | 14.1.1, 14.1.2, 14.1.3 |
| [`$bdd-steel-thread`](../skills/bdd-steel-thread/SKILL.md) | Establish a thin end-to-end sequence across a legacy product | 14.1.4, 14.1.5 |
| [`$bdd-split-by-rule`](../skills/bdd-split-by-rule/SKILL.md) | Plan incremental automation of a large journey by business rule | 14.1.5, 14.1.6 |
| [`$bdd-task-analysis`](../skills/bdd-task-analysis/SKILL.md) | Use hierarchical task analysis to break an existing workflow into automatable tasks | 14.1.6 |
| [`$bdd-actor-context`](../skills/bdd-actor-context/SKILL.md) | Carry business context through a Serenity/JS specification | 14.2.1, 14.2.2, 14.2.3, 14.3 |

### 15 · Portability

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-task-substitution`](../skills/bdd-task-substitution/SKILL.md) | Design substitutable domain tasks outside-in | 15.1.1, 15.1.2, 15.1.3, 15.1.4, 15.1.6 |
| [`$bdd-blended-testing`](../skills/bdd-blended-testing/SKILL.md) | Combine API setup with UI interactions without weakening acceptance proof | 15.1.5 |
| [`$bdd-verification-task`](../skills/bdd-verification-task/SKILL.md) | Implement reusable assertions with domain-specific failure messages | 15.1.7 |
| [`$bdd-eventual-outcome`](../skills/bdd-eventual-outcome/SKILL.md) | Verify an asynchronous API or batch outcome without repeating the command | 15.1.7 |
| [`$bdd-portable-web`](../skills/bdd-portable-web/SKILL.md) | Decouple web tests from a specific browser driver with Serenity/JS | 15.2.1, 15.2.2, 15.2.3, 15.2.4, 15.2.5, 15.2.7 |
| [`$bdd-element-query`](../skills/bdd-element-query/SKILL.md) | Select a nested widget by its domain content in Serenity/JS | 15.2.6 |
| [`$bdd-share-test-code`](../skills/bdd-share-test-code/SKILL.md) | Share version-compatible component test helpers across projects | 15.2.8 |

### 16 · Evidence

| Command | When to use | Sections |
|---|---|---|
| [`$bdd-living-docs`](../skills/bdd-living-docs/SKILL.md) | Build living documentation from executable acceptance evidence | 16.1, 16.5.1, 16.5.2, 16.5.3 |
| [`$bdd-release-evidence`](../skills/bdd-release-evidence/SKILL.md) | Distinguish feature readiness from coverage of promised scope | 16.2.1, 16.2.2 |
| [`$bdd-backlog-links`](../skills/bdd-backlog-links/SKILL.md) | Connect backlog requirements and executable examples without duplicate ownership | 16.3, 16.4 |
| [`$bdd-spec-sync`](../skills/bdd-spec-sync/SKILL.md) | Check synchronization between a business editor and versioned feature files | 16.3, 16.4 |
| [`$bdd-release-filter`](../skills/bdd-release-filter/SKILL.md) | Verify that a release-specific report contains the intended scenarios | 16.5.2, 16.5.3 |
| [`$bdd-technical-docs`](../skills/bdd-technical-docs/SKILL.md) | Generate developer-facing documentation from low-level specifications | 16.5.4, 16.5.5 |
| [`$bdd-legacy-docs`](../skills/bdd-legacy-docs/SKILL.md) | Document legacy behavior without turning accidental bugs into requirements | 16.6 |

## ISTQB · 53 workflows

### 1 · Foundations

| Command | When to use | FL objectives |
|---|---|---|
| [`$istqb-test-objectives`](../skills/istqb-test-objectives/SKILL.md) | Define test objectives when stakeholders disagree about what evidence matters | 1.1.1, 1.2.1 |
| [`$istqb-failure-analysis`](../skills/istqb-failure-analysis/SKILL.md) | Separate observed failures from suspected causes before debugging | 1.1.2, 1.2.3 |
| [`$istqb-quality-ownership`](../skills/istqb-quality-ownership/SKILL.md) | Assign shared responsibility for prevention and product checks | 1.2.2, 1.5.2 |
| [`$istqb-challenge-test-strategy`](../skills/istqb-challenge-test-strategy/SKILL.md) | Challenge misleading confidence in a green suite | 1.3.1 |
| [`$istqb-test-workflow`](../skills/istqb-test-workflow/SKILL.md) | Organize test activities and reusable artifacts for a delivery context | 1.4.1, 1.4.2, 1.4.3 |
| [`$istqb-test-completion`](../skills/istqb-test-completion/SKILL.md) | Close a test phase without losing unresolved defects or reusable fixtures | 1.4.1, 5.3.2 |
| [`$istqb-pair-testing`](../skills/istqb-pair-testing/SKILL.md) | Plan a paired testing session for a high-uncertainty behavior | 1.4.1, 1.5.2 |
| [`$istqb-trace`](../skills/istqb-trace/SKILL.md) | Audit bidirectional requirements traceability and missing test coverage | 1.4.4 |
| [`$istqb-test-independence`](../skills/istqb-test-independence/SKILL.md) | Select the degree of independent testing for a risky change | 1.4.5, 1.5.3 |
| [`$istqb-finding-feedback`](../skills/istqb-finding-feedback/SKILL.md) | Communicate a disputed quality finding constructively | 1.5.1 |

### 2 · Lifecycle

| Command | When to use | FL objectives |
|---|---|---|
| [`$istqb-lifecycle`](../skills/istqb-lifecycle/SKILL.md) | Align verification with iterative, sequential or hybrid delivery | 2.1.1, 2.1.2 |
| [`$istqb-test-first`](../skills/istqb-test-first/SKILL.md) | Choose between test-driven, acceptance-driven and behavior-driven development | 2.1.3 |
| [`$istqb-pipeline`](../skills/istqb-pipeline/SKILL.md) | Plan DevOps feedback stages for automated testing | 2.1.4 |
| [`$istqb-shift-left`](../skills/istqb-shift-left/SKILL.md) | Find defects earlier without losing late-stage evidence | 2.1.5 |
| [`$istqb-retrospective`](../skills/istqb-retrospective/SKILL.md) | Run a test retrospective after a release or escaped defect | 2.1.6 |
| [`$istqb-test-levels`](../skills/istqb-test-levels/SKILL.md) | Allocate checks across component, integration, system and acceptance levels | 2.2.1 |
| [`$istqb-acceptance-mode`](../skills/istqb-acceptance-mode/SKILL.md) | Select acceptance participants and conditions for a rollout | 2.2.1 |
| [`$istqb-test-types`](../skills/istqb-test-types/SKILL.md) | Identify missing functional, quality and structural test perspectives | 2.2.2 |
| [`$istqb-regression`](../skills/istqb-regression/SKILL.md) | Verify a specific fix and guard neighboring behavior | 2.2.3 |
| [`$istqb-maintenance`](../skills/istqb-maintenance/SKILL.md) | Scope testing for upgrades, migration, retirement or operational changes | 2.3.1 |

### 3 · Review

| Command | When to use | FL objectives |
|---|---|---|
| [`$istqb-static-review`](../skills/istqb-static-review/SKILL.md) | Inspect specifications, code and other artifacts before execution | 3.1.1, 3.1.2, 3.1.3 |
| [`$istqb-review-feedback`](../skills/istqb-review-feedback/SKILL.md) | Design early stakeholder feedback for unfinished requirements | 3.2.1, 3.2.5 |
| [`$istqb-review-process`](../skills/istqb-review-process/SKILL.md) | Select and facilitate a walkthrough, technical review or inspection | 3.2.2, 3.2.3, 3.2.4 |

### 4 · Test design

| Command | When to use | FL objectives |
|---|---|---|
| [`$istqb-select-technique`](../skills/istqb-select-technique/SKILL.md) | Choose specification, code or experience based test techniques | 4.1.1, 4.3.3 |
| [`$istqb-partitions`](../skills/istqb-partitions/SKILL.md) | Reduce large input domains with equivalence partitioning | 4.2.1 |
| [`$istqb-each-choice`](../skills/istqb-each-choice/SKILL.md) | Build a compact multidimensional suite with Each Choice coverage | 4.2.1 |
| [`$istqb-boundaries`](../skills/istqb-boundaries/SKILL.md) | Generate two-value or three-value boundary cases for ordered domains | 4.2.2 |
| [`$istqb-decision-table`](../skills/istqb-decision-table/SKILL.md) | Find gaps and contradictions in combinations of business rules | 4.2.3 |
| [`$istqb-states`](../skills/istqb-states/SKILL.md) | Generate state-transition tests for cancellation, retry and illegal actions | 4.2.4 |
| [`$istqb-statement-coverage`](../skills/istqb-statement-coverage/SKILL.md) | Locate unexecuted statements and design targeted checks | 4.3.1 |
| [`$istqb-branch-coverage`](../skills/istqb-branch-coverage/SKILL.md) | Expose untested branches and loop exits | 4.3.2 |
| [`$istqb-error-guessing`](../skills/istqb-error-guessing/SKILL.md) | Predict likely faults from incidents and implementation habits | 4.4.1 |
| [`$istqb-explore`](../skills/istqb-explore/SKILL.md) | Run a time-boxed exploratory test session under uncertainty | 4.4.2 |
| [`$istqb-checklist`](../skills/istqb-checklist/SKILL.md) | Build a reusable checklist for recurring quality failures | 4.4.3 |
| [`$istqb-user-story`](../skills/istqb-user-story/SKILL.md) | Co-write a testable user story from competing perspectives | 4.5.1 |
| [`$istqb-criteria`](../skills/istqb-criteria/SKILL.md) | Select scenario or rule form for measurable acceptance criteria | 4.5.2 |
| [`$istqb-atdd`](../skills/istqb-atdd/SKILL.md) | Derive acceptance tests collaboratively before implementation | 4.5.3 |

### 5 · Management

| Command | When to use | FL objectives |
|---|---|---|
| [`$istqb-test-plan`](../skills/istqb-test-plan/SKILL.md) | Plan test effort for a release and its next iteration | 5.1.1, 5.1.2 |
| [`$istqb-entry-exit`](../skills/istqb-entry-exit/SKILL.md) | Decide whether a test stage can start or finish | 5.1.3 |
| [`$istqb-estimate-history`](../skills/istqb-estimate-history/SKILL.md) | Forecast testing effort from past ratios or observed throughput | 5.1.4 |
| [`$istqb-estimate-delphi`](../skills/istqb-estimate-delphi/SKILL.md) | Reconcile conflicting expert test estimates with Wideband Delphi or planning poker | 5.1.4 |
| [`$istqb-estimate-three-point`](../skills/istqb-estimate-three-point/SKILL.md) | Calculate a three-point test effort forecast under uncertainty | 5.1.4 |
| [`$istqb-prioritize-tests`](../skills/istqb-prioritize-tests/SKILL.md) | Order runnable cases under limited time | 5.1.5 |
| [`$istqb-test-pyramid`](../skills/istqb-test-pyramid/SKILL.md) | Rebalance a slow or fragile suite across test layers | 5.1.6 |
| [`$istqb-quadrants`](../skills/istqb-quadrants/SKILL.md) | Audit a test strategy for missing perspectives using four quadrants | 5.1.7 |
| [`$istqb-risk-analysis`](../skills/istqb-risk-analysis/SKILL.md) | Translate product and delivery risks into test depth | 5.2.1, 5.2.2, 5.2.3 |
| [`$istqb-risk-control`](../skills/istqb-risk-control/SKILL.md) | Track residual exposure after mitigation | 5.2.4 |
| [`$istqb-test-monitor`](../skills/istqb-test-monitor/SKILL.md) | Detect drift in test progress and choose corrective actions | 5.3.1 |
| [`$istqb-test-report`](../skills/istqb-test-report/SKILL.md) | Prepare progress or completion reports for a specific audience | 5.3.2, 5.3.3 |
| [`$istqb-baseline`](../skills/istqb-baseline/SKILL.md) | Make a test result reproducible across configuration changes | 5.4.1 |
| [`$istqb-defect-report`](../skills/istqb-defect-report/SKILL.md) | Write a reproducible defect report and follow its disposition | 5.5.1 |

### 6 · Tools

| Command | When to use | FL objectives |
|---|---|---|
| [`$istqb-tool-selection`](../skills/istqb-tool-selection/SKILL.md) | Choose testing tools for an identified workflow bottleneck | 6.1.1 |
| [`$istqb-automation-value`](../skills/istqb-automation-value/SKILL.md) | Decide whether an acceptance check merits automation | 6.2.1 |

## Modern Software Testing Techniques

Use `$mst-domain-scope` to check a decision rule or `$mst-choose-model` for a workflow. See [worked examples](modern-examples.md) and [coverage notes](sources.md#modern-software-testing-techniques).

### Test strategy and fault detection

| Command | When to use | PDF pages |
|---|---|---|
| [`$mst-defect-prevention`](../skills/mst-defect-prevention/SKILL.md) | Turn recurring defects into preventive controls at the stage that introduced them | 16–23 |
| [`$mst-classify-fault`](../skills/mst-classify-fault/SKILL.md) | Distinguish a wrong branch from a wrong calculation using the specification | 24–27 |
| [`$mst-tailor-policy`](../skills/mst-tailor-policy/SKILL.md) | Turn an organization-wide test policy into practical project rules | 28–30, 49–51 |
| [`$mst-cost-of-testing`](../skills/mst-cost-of-testing/SKILL.md) | Choose test depth by comparing prevention effort and expected defect costs | 29–34 |
| [`$mst-design-contract`](../skills/mst-design-contract/SKILL.md) | Specify the test design for a single condition before generating cases | 30–38 |
| [`$mst-coverage-gap`](../skills/mst-coverage-gap/SKILL.md) | Reconcile intended test selection with runtime coverage | 35–37 |
| [`$mst-isolate-interaction`](../skills/mst-isolate-interaction/SKILL.md) | Localize a failure in a combined test without assuming that only one input is wrong | 36–38, 139–141 |
| [`$mst-test-oracle`](../skills/mst-test-oracle/SKILL.md) | Design an independent expected result when a test outcome is hard to calculate | 38–41 |
| [`$mst-fixture-recipe`](../skills/mst-fixture-recipe/SKILL.md) | Make a difficult test setup reproducible across reruns | 38–41 |
| [`$mst-mutation-audit`](../skills/mst-mutation-audit/SKILL.md) | Evaluate a test suite by seeding one realistic fault at a time in a disposable copy | 41–45 |
| [`$mst-requirement-granularity`](../skills/mst-requirement-granularity/SKILL.md) | Choose requirement detail that permits precise tests without unnecessary churn | 45–48 |
| [`$mst-refresh-regression`](../skills/mst-refresh-regression/SKILL.md) | Decide which old tests to keep when code or requirements change | 49–56 |
| [`$mst-defect-clusters`](../skills/mst-defect-clusters/SKILL.md) | Check whether prior failures justify concentrating the next test cycle | 51–54 |

### Model-based testing

| Command | When to use | PDF pages |
|---|---|---|
| [`$mst-choose-model`](../skills/mst-choose-model/SKILL.md) | Select stateless, stateful or mixed modeling for each part of a journey | 57–58, 102–107, 129–132 |
| [`$mst-interaction-faults`](../skills/mst-interaction-faults/SKILL.md) | Find higher-order faults caused by combinations or action order | 58–62 |
| [`$mst-one-phase-model`](../skills/mst-one-phase-model/SKILL.md) | Generate runnable tests from a stable machine-readable behavioral model | 62–69 |
| [`$mst-adapt-model`](../skills/mst-adapt-model/SKILL.md) | Bind semi-abstract model commands to a runner without embedding selectors in the model | 66–69 |
| [`$mst-path-oracle`](../skills/mst-path-oracle/SKILL.md) | Attach expected results to generated paths when the same step has multiple valid responses | 66–72 |
| [`$mst-two-phase-model`](../skills/mst-two-phase-model/SKILL.md) | Separate early model-based test design from later automation | 69–73 |
| [`$mst-stateless-model`](../skills/mst-stateless-model/SKILL.md) | Build a compact action graph when prior history rarely changes the response | 73–82 |
| [`$mst-switch-coverage`](../skills/mst-switch-coverage/SKILL.md) | Choose sequence length for adjacent-transition coverage without path explosion | 76–82 |
| [`$mst-use-case-extensions`](../skills/mst-use-case-extensions/SKILL.md) | Generate tests from a use case and its numbered exceptions | 82–86 |
| [`$mst-guarded-machine`](../skills/mst-guarded-machine/SKILL.md) | Choose explicit FSM states or an extended state machine with guard variables | 86–91 |
| [`$mst-select-states`](../skills/mst-select-states/SKILL.md) | Reduce raw program states to meaningful test states without losing behavior | 91–94 |
| [`$mst-model-change`](../skills/mst-model-change/SKILL.md) | Maintain state models and decide which generated tests need revalidation | 94–102 |
| [`$mst-model-completeness`](../skills/mst-model-completeness/SKILL.md) | Discover missing business rules through removal and re-entry sequences | 95–103, 114–118 |
| [`$mst-action-state`](../skills/mst-action-state/SKILL.md) | Build an action-state model that mixes simple actions with history-sensitive checkpoints | 104–114 |
| [`$mst-fork-join`](../skills/mst-fork-join/SKILL.md) | Represent alternative model paths and safe joins without inventing sequences | 108–112 |
| [`$mst-all-transition-plus`](../skills/mst-all-transition-plus/SKILL.md) | Apply all-transition+ coverage by exercising self-loops before leaving each state | 112–114 |
| [`$mst-compose-models`](../skills/mst-compose-models/SKILL.md) | Reuse a shared starting state or labeled submodel across journeys | 112–113 |
| [`$mst-arrival-probe`](../skills/mst-arrival-probe/SKILL.md) | Expose a hidden state with a follow-up action after a transition | 114–123 |
| [`$mst-model-crosscheck`](../skills/mst-model-crosscheck/SKILL.md) | Cross-check a textual action-state model against a statechart | 122–125 |
| [`$mst-history-replay`](../skills/mst-history-replay/SKILL.md) | Test undo, redo and editing across states that appear identical | 126–129 |
| [`$mst-benchmark-models`](../skills/mst-benchmark-models/SKILL.md) | Compare alternative test models on the same fault and effort baseline | 129–132, 248–256 |

### Partitions and combinations

| Command | When to use | PDF pages |
|---|---|---|
| [`$mst-domain-scope`](../skills/mst-domain-scope/SKILL.md) | Assess whether optimized domain testing (ODT), also called general predicate testing, fits a rule | 133–134, 145–148, 169–170 |
| [`$mst-cause-effect`](../skills/mst-cause-effect/SKILL.md) | Translate constrained input conditions into a cause-effect graph | 134–138 |
| [`$mst-category-partition`](../skills/mst-category-partition/SKILL.md) | Decompose a function into input categories before expanding combinations | 134–138 |
| [`$mst-border-partitions`](../skills/mst-border-partitions/SKILL.md) | Select representative cases directly from borders when full partitioning is ambiguous | 137–141 |
| [`$mst-t-wise`](../skills/mst-t-wise/SKILL.md) | Build constrained pairwise or higher-strength interaction coverage | 141–143 |
| [`$mst-base-choice`](../skills/mst-base-choice/SKILL.md) | Vary one input at a time around a realistic operational baseline | 142–144 |
| [`$mst-diff-pair`](../skills/mst-diff-pair/SKILL.md) | Design a limited interaction suite using diff-pair diversity | 143–144 |
| [`$mst-balanced-array`](../skills/mst-balanced-array/SKILL.md) | Check whether a proposed orthogonal test array balances factor combinations | 143–144 |
| [`$mst-adaptive-combinations`](../skills/mst-adaptive-combinations/SKILL.md) | Use prior test results to select the next combinations under a budget | 143–144 |

### Boundary and predicate tests

| Command | When to use | PDF pages |
|---|---|---|
| [`$mst-four-point`](../skills/mst-four-point/SKILL.md) | Probe an ordered threshold using four-point boundary tests | 145–154 |
| [`$mst-predicate-mutants`](../skills/mst-predicate-mutants/SKILL.md) | Audit predicate cases with an operator and threshold mutation matrix | 149–154, 157–165 |
| [`$mst-equality-probes`](../skills/mst-equality-probes/SKILL.md) | Test equality, inequality and Boolean decisions where ordinary four-point selection does not apply | 152–154 |
| [`$mst-tiered-ranges`](../skills/mst-tiered-ranges/SKILL.md) | Cover adjacent intervals without testing every tier independently | 154–155 |
| [`$mst-two-clause`](../skills/mst-two-clause/SKILL.md) | Create six discriminating cases for two independent ordered comparisons | 156–164 |
| [`$mst-compound-predicate`](../skills/mst-compound-predicate/SKILL.md) | Reduce a mixed conjunction while keeping each atomic condition independently testable | 165–167 |
| [`$mst-range-box`](../skills/mst-range-box/SKILL.md) | Probe multidimensional intervals without enumerating every corner | 167–168 |

### Optimized domain testing

| Command | When to use | PDF pages |
|---|---|---|
| [`$mst-odt-boundaries`](../skills/mst-odt-boundaries/SKILL.md) | Generate optimized domain tests starting from several overlapping boundaries | 169–177 |
| [`$mst-merge-cases`](../skills/mst-merge-cases/SKILL.md) | Reduce symbolic test cases without losing selection obligations | 170–177, 187–189 |
| [`$mst-odt-rules`](../skills/mst-odt-rules/SKILL.md) | Generate optimized domain tests from a decision table or policy | 177–187 |
| [`$mst-partition-union`](../skills/mst-partition-union/SKILL.md) | Protect against alternate valid decompositions of the same rule set | 189–198 |
| [`$mst-independent-design`](../skills/mst-independent-design/SKILL.md) | Challenge correlated errors between the tester's model and the developer's rule | 198–199, 235–236 |
| [`$mst-odt-test-first`](../skills/mst-odt-test-first/SKILL.md) | Use domain examples to drive implementation of a rule-heavy function | 199–205 |
| [`$mst-model-depth`](../skills/mst-model-depth/SKILL.md) | Choose black-box, gray-box or white-box domain suites for each CI stage | 205–216 |
| [`$mst-challenge-grid`](../skills/mst-challenge-grid/SKILL.md) | Look for blind spots in a large Cartesian product of nearby boundary values | 216–219 |
| [`$mst-state-domains`](../skills/mst-state-domains/SKILL.md) | Combine action-state paths and optimized domain testing | 219–220 |

### Reproduction and collaboration

| Command | When to use | PDF pages |
|---|---|---|
| [`$mst-stable-identity`](../skills/mst-stable-identity/SKILL.md) | Specify stable test identifiers for repeated controls and mutable lists | 221–225 |
| [`$mst-reduce-path`](../skills/mst-reduce-path/SKILL.md) | Shorten a long failing action sequence while preserving the original failure | 225–228 |
| [`$mst-delta-debug`](../skills/mst-delta-debug/SKILL.md) | Minimize a failure-inducing input with delta debugging | 228–230, 246–247 |
| [`$mst-flaky-window`](../skills/mst-flaky-window/SKILL.md) | Isolate a timing-dependent failure by contrasting successful and failing runs | 230–232 |
| [`$mst-team-skills`](../skills/mst-team-skills/SKILL.md) | Identify missing testing or development capabilities for a specific delivery team | 232–241 |
| [`$mst-joint-review`](../skills/mst-joint-review/SKILL.md) | Run a developer and tester handoff before and after a risky change | 236–240 |
| [`$mst-testing-economics`](../skills/mst-testing-economics/SKILL.md) | Estimate the value of improving defect detection using a project's own history | 242–245 |

### Tool input

| Command | When to use | PDF pages |
|---|---|---|
| [`$mst-odt-input`](../skills/mst-odt-input/SKILL.md) | Prepare and validate a local input file for the book's ODT tool format | 257–259 |
