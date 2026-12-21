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

## BDD · 112 workflows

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

### BDD focused procedures

| Command | When to use | PDF pages |
|---|---|---|
| [`$bdd-value-bridge`](../skills/bdd-value-bridge/SKILL.md) | Translate a feature goal into a measurable business effect | 114–117 |
| [`$bdd-epic-landscape`](../skills/bdd-epic-landscape/SKILL.md) | Build an epic landscape from several discovery canvases | 133–139 |
| [`$bdd-workshop-exit`](../skills/bdd-workshop-exit/SKILL.md) | Decide whether an example mapping session has enough evidence to end | 178–181 |
| [`$bdd-alternate-flow`](../skills/bdd-alternate-flow/SKILL.md) | Recover the join point of an alternate journey | 182–186 |
| [`$bdd-feature-preamble`](../skills/bdd-feature-preamble/SKILL.md) | Write a feature introduction that exposes hidden obligations | 196–202 |
| [`$bdd-table-scope`](../skills/bdd-table-scope/SKILL.md) | Choose between one data table and independent outline cases | 202–206 |
| [`$bdd-tag-selection`](../skills/bdd-tag-selection/SKILL.md) | Audit the scenarios selected by a Cucumber tag expression | 210–214 |
| [`$bdd-background-scope`](../skills/bdd-background-scope/SKILL.md) | Scope shared Gherkin setup to the rules that need it | 213–215 |
| [`$bdd-rule-examples`](../skills/bdd-rule-examples/SKILL.md) | Use a Gherkin Rule to separate conflicting examples | 214–220 |
| [`$bdd-automation-triage`](../skills/bdd-automation-triage/SKILL.md) | Decide which acceptance scenarios merit automation | 235–237 |
| [`$bdd-runner-discovery`](../skills/bdd-runner-discovery/SKILL.md) | Diagnose why a Java or TypeScript runner finds zero scenarios | 241–247 |
| [`$bdd-expression-variants`](../skills/bdd-expression-variants/SKILL.md) | Accept controlled wording variants in Cucumber Expressions | 248–253 |
| [`$bdd-regex-captures`](../skills/bdd-regex-captures/SKILL.md) | Audit regular expression step captures | 253–256 |
| [`$bdd-table-transformer`](../skills/bdd-table-transformer/SKILL.md) | Map a Cucumber data table into domain objects | 256–260 |
| [`$bdd-hook-order`](../skills/bdd-hook-order/SKILL.md) | Verify paired setup and teardown under partial failure | 262–266 |
| [`$bdd-container-lifecycle`](../skills/bdd-container-lifecycle/SKILL.md) | Rehearse disposable database startup in acceptance tests | 267–270 |
| [`$bdd-persona-fixture`](../skills/bdd-persona-fixture/SKILL.md) | Resolve named persona data into isolated scenario fixtures | 274–276 |
| [`$bdd-rendering-oracle`](../skills/bdd-rendering-oracle/SKILL.md) | Separate screen formatting errors from incorrect business values | 289–291 |
| [`$bdd-testability-contract`](../skills/bdd-testability-contract/SKILL.md) | Define stable observation points for a dynamic interface | 316–318 |
| [`$bdd-component-object`](../skills/bdd-component-object/SKILL.md) | Extract a repeatable component from a page object | 324–331 |
| [`$bdd-action-query`](../skills/bdd-action-query/SKILL.md) | Split a stateful UI helper into actions and read-only queries | 338–340 |
| [`$bdd-wait-interaction`](../skills/bdd-wait-interaction/SKILL.md) | Represent synchronization as a reusable Screenplay interaction | 353–357 |
| [`$bdd-cast-resolution`](../skills/bdd-cast-resolution/SKILL.md) | Resolve actor names and pronouns on a Screenplay stage | 365–368 |
| [`$bdd-creation-receipt`](../skills/bdd-creation-receipt/SKILL.md) | Capture server-assigned resource identity from a creation response | 380–386 |
| [`$bdd-fixture-cleanup`](../skills/bdd-fixture-cleanup/SKILL.md) | Verify API fixture teardown without concealing the scenario result | 388–392 |
| [`$bdd-consequence-map`](../skills/bdd-consequence-map/SKILL.md) | Find observable consequences in an undocumented legacy workflow | 400–405 |
| [`$bdd-actor-notes`](../skills/bdd-actor-notes/SKILL.md) | Verify deferred actor data across Screenplay tasks | 412–418 |
| [`$bdd-step-completion`](../skills/bdd-step-completion/SKILL.md) | Prove asynchronous step completion before reporting success | 415–420 |
| [`$bdd-task-reuse`](../skills/bdd-task-reuse/SKILL.md) | Extract a reusable subtask across journeys | 430–435 |
| [`$bdd-companion-object`](../skills/bdd-companion-object/SKILL.md) | Choose between lean and companion page objects | 444–447 |
| [`$bdd-readiness-matrix`](../skills/bdd-readiness-matrix/SKILL.md) | Reconcile feature readiness with requirement coverage | 458–463 |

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

### Domain and model testing focused procedures

| Command | When to use | PDF pages |
|---|---|---|
| [`$mst-selection-stop`](../skills/mst-selection-stop/SKILL.md) | Define a test design stopping rule before execution | 27–35 |
| [`$mst-closure-inventory`](../skills/mst-closure-inventory/SKILL.md) | Reconcile unexecuted tests at closure | 40–42 |
| [`$mst-mutant-equivalence`](../skills/mst-mutant-equivalence/SKILL.md) | Separate equivalent changes from inadequate tests | 42–45 |
| [`$mst-fault-masking`](../skills/mst-fault-masking/SKILL.md) | Expose cancelling defects in combined calculations | 58–62 |
| [`$mst-abstraction-gap`](../skills/mst-abstraction-gap/SKILL.md) | Audit abstract paths for missing concrete test data | 63–73 |
| [`$mst-stateless-history`](../skills/mst-stateless-history/SKILL.md) | Find hidden dependencies in a supposedly stateless rule | 73–82 |
| [`$mst-path-traceability`](../skills/mst-path-traceability/SKILL.md) | Link a requirement to a transition sequence | 86–91 |
| [`$mst-state-split`](../skills/mst-state-split/SKILL.md) | Split a model state using a distinguishing continuation | 91–98 |
| [`$mst-initial-state`](../skills/mst-initial-state/SKILL.md) | Reuse a model state with an executable setup prefix | 104–112 |
| [`$mst-loop-order`](../skills/mst-loop-order/SKILL.md) | Test whether self-loop ordering changes exit behavior | 112–114 |
| [`$mst-response-completion`](../skills/mst-response-completion/SKILL.md) | Complete missing oracles in a two-phase model | 114–122 |
| [`$mst-paired-reversal`](../skills/mst-paired-reversal/SKILL.md) | Test reversal of a compound edit | 126–129 |
| [`$mst-operator-signature`](../skills/mst-operator-signature/SKILL.md) | Diagnose a mistaken comparison from a truth signature | 146–154 |
| [`$mst-closed-corner`](../skills/mst-closed-corner/SKILL.md) | Construct a six-case closed boundary intersection | 156–160 |
| [`$mst-mixed-corner`](../skills/mst-mixed-corner/SKILL.md) | Test one open and one closed endpoint together | 160–161 |
| [`$mst-open-corner`](../skills/mst-open-corner/SKILL.md) | Test the intersection of two strict inequalities | 161–163 |
| [`$mst-or-complement`](../skills/mst-or-complement/SKILL.md) | Design independent witnesses for disjunctive predicates | 162–166 |
| [`$mst-boundary-vs-rule`](../skills/mst-boundary-vs-rule/SKILL.md) | Choose between boundary-first and rule-first domain optimization | 169–179 |
| [`$mst-dependent-domain`](../skills/mst-dependent-domain/SKILL.md) | Resolve infeasible domain witnesses under input constraints | 177–191 |
| [`$mst-policy-precedence`](../skills/mst-policy-precedence/SKILL.md) | Distinguish cumulative awards from exclusive policy tiers | 183–198 |
| [`$mst-double-fault`](../skills/mst-double-fault/SKILL.md) | Test the test designer’s boundary assumption | 198–199 |
| [`$mst-black-box-domain`](../skills/mst-black-box-domain/SKILL.md) | Build a domain suite using only external behavior | 205–210 |
| [`$mst-gray-box-domain`](../skills/mst-gray-box-domain/SKILL.md) | Reduce domain tests using known validation stages | 210–216 |
| [`$mst-white-box-domain`](../skills/mst-white-box-domain/SKILL.md) | Bind a branch-derived suite to a code revision | 216–219 |
| [`$mst-failure-signature`](../skills/mst-failure-signature/SKILL.md) | Preserve the correct failure when reducing an input | 226–232 |
| [`$mst-suite-differential`](../skills/mst-suite-differential/SKILL.md) | Compare generated suites by observable obligations | 248–257 |
| [`$mst-interval-encoding`](../skills/mst-interval-encoding/SKILL.md) | Validate an ODT interval translation by round trip | 257–259 |

## Evals for AI Engineers

Start with `$evals-diagnose-gap` to investigate an issue or `$evals-improvement-loop` to plan a quality cycle. See the [selector](routing.md#evals-for-ai-engineers), [worked cases](evals-examples.md) and [coverage notes](sources.md#evals-for-ai-engineers).

### 1 · Scope and diagnosis (3)

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-diagnose-gap`](../skills/evals-diagnose-gap/SKILL.md) | Diagnose why an AI feature misses its intended outcome | 21–28 |
| [`$evals-improvement-loop`](../skills/evals-improvement-loop/SKILL.md) | Plan a measurable AI quality improvement cycle | 18–20, 26–28, 221–223 |
| [`$evals-oversight`](../skills/evals-oversight/SKILL.md) | Match AI oversight to whether users can detect and repair mistakes | 16–18, 24–25 |

### 2 · Evaluation design (9)

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-map-pipeline`](../skills/evals-map-pipeline/SKILL.md) | Locate evaluation points in an LLM application | 29–40, 146–149 |
| [`$evals-prompt-contract`](../skills/evals-prompt-contract/SKILL.md) | Turn a vague prompt into a testable behavior contract | 40–43, 205–207 |
| [`$evals-comparison`](../skills/evals-comparison/SKILL.md) | Choose between absolute scoring and pairwise AI comparisons | 47–49 |
| [`$evals-version-trace`](../skills/evals-version-trace/SKILL.md) | Isolate prompt, model and retrieval drift across two AI versions | 40–44, 153–154, 171–172 |
| [`$evals-search-baseline`](../skills/evals-search-baseline/SKILL.md) | Decide whether semantic or hybrid retrieval beats keyword search | 33–35, 43–44, 129–131 |
| [`$evals-tool-contract`](../skills/evals-tool-contract/SKILL.md) | Repair tool definitions that cause ambiguous or impossible calls | 35–38, 44–47, 149–152 |
| [`$evals-loop-exit`](../skills/evals-loop-exit/SKILL.md) | Test when a tool loop should finish, stop or ask for help | 38–40, 45–47, 153–154 |
| [`$evals-reference-policy`](../skills/evals-reference-policy/SKILL.md) | Decide which parts of an AI result need trusted reference answers | 47–50, 93–95 |
| [`$evals-leaderboard`](../skills/evals-leaderboard/SKILL.md) | Rank multiple AI configurations on shared product cases | 48–49 |

### 3 · Error analysis (7)

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-trace-sample`](../skills/evals-trace-sample/SKILL.md) | Build a representative starting set of application traces | 52–57, 66–68 |
| [`$evals-synthetic-queries`](../skills/evals-synthetic-queries/SKILL.md) | Bootstrap realistic test inputs when production traces are scarce | 56–59, 66–67 |
| [`$evals-open-code`](../skills/evals-open-code/SKILL.md) | Read AI traces for the first observable failure without a predefined taxonomy | 60–62 |
| [`$evals-axial-code`](../skills/evals-axial-code/SKILL.md) | Consolidate free-form trace notes into a failure taxonomy | 62–64 |
| [`$evals-failure-matrix`](../skills/evals-failure-matrix/SKILL.md) | Measure recurring failure modes across a trace collection | 64–68 |
| [`$evals-taxonomy-refresh`](../skills/evals-taxonomy-refresh/SKILL.md) | Revise failure categories as new traces challenge old definitions | 62–68, 175–176 |
| [`$evals-targeted-relabel`](../skills/evals-targeted-relabel/SKILL.md) | Measure a particular fix when initial notes record only the first failure | 52–55, 65–68 |

### 4 · Human labels (8)

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-review-panel`](../skills/evals-review-panel/SKILL.md) | Decide who should label AI behavior and resolve disputed criteria | 69–72 |
| [`$evals-rubric`](../skills/evals-rubric/SKILL.md) | Write a binary human rubric for one AI failure mode | 71–73, 83–86 |
| [`$evals-annotation-round`](../skills/evals-annotation-round/SKILL.md) | Run an independent annotation round for AI evaluation | 71–74, 86–89 |
| [`$evals-agreement`](../skills/evals-agreement/SKILL.md) | Measure reviewer agreement while accounting for chance and missing labels | 74–81 |
| [`$evals-alignment-session`](../skills/evals-alignment-session/SKILL.md) | Resolve reviewer disagreements by repairing the rubric | 81–88 |
| [`$evals-label-drift`](../skills/evals-label-drift/SKILL.md) | Check whether human evaluation standards change over time | 86–89, 174–175 |
| [`$evals-scale-labeling`](../skills/evals-scale-labeling/SKILL.md) | Expand a calibrated pilot into a trusted human reference set | 70–73, 86–89, 116 |
| [`$evals-review-independence`](../skills/evals-review-independence/SKILL.md) | Audit whether reviewer agreement reflects shared grading assistance | 86–89, 196–197 |

### 5 · Automated evaluators (11)

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-metric-design`](../skills/evals-metric-design/SKILL.md) | Choose a measurement for a persistent AI failure | 91–96, 113–115 |
| [`$evals-judge-prompt`](../skills/evals-judge-prompt/SKILL.md) | Design a single-criterion LLM judge prompt | 96–100 |
| [`$evals-judge-splits`](../skills/evals-judge-splits/SKILL.md) | Partition scarce human labels for judge development and final testing | 100–102 |
| [`$evals-calibrate-judge`](../skills/evals-calibrate-judge/SKILL.md) | Improve a judge using false passes and false rejections | 100–103, 113–115 |
| [`$evals-correct-rate`](../skills/evals-correct-rate/SKILL.md) | Estimate application success after accounting for judge errors | 103–111 |
| [`$evals-judge-bootstrap`](../skills/evals-judge-bootstrap/SKILL.md) | Estimate uncertainty in a judge-corrected pass rate | 105–111 |
| [`$evals-candidate-set`](../skills/evals-candidate-set/SKILL.md) | Evaluate several AI suggestions for the same input | 112–113 |
| [`$evals-code-grader`](../skills/evals-code-grader/SKILL.md) | Implement deterministic checks for AI outputs with equivalent valid forms | 93–96, 115–116 |
| [`$evals-diversity`](../skills/evals-diversity/SKILL.md) | Detect repetition among AI suggestions over a relevant time window | 112–113 |
| [`$evals-judge-stability`](../skills/evals-judge-stability/SKILL.md) | Measure verdict flips when a judge grades the same trace repeatedly | 113–115 |
| [`$evals-judge-bias`](../skills/evals-judge-bias/SKILL.md) | Check whether a judge rewards position, length or its own style | 96–98, 113–114 |

### 6 · Multi-turn conversations (8)

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-session-score`](../skills/evals-session-score/SKILL.md) | Grade a multi-turn conversation against the final user goal | 117–120, 123–127 |
| [`$evals-memory-lifecycle`](../skills/evals-memory-lifecycle/SKILL.md) | Test whether an assistant retains, updates and retires facts across sessions | 119–121 |
| [`$evals-turn-replay`](../skills/evals-turn-replay/SKILL.md) | Isolate a conversational failure by replaying the prefix | 121–123, 126–127 |
| [`$evals-user-simulation`](../skills/evals-user-simulation/SKILL.md) | Design realistic simulated conversations for missing coverage | 121–124 |
| [`$evals-perturb-dialogue`](../skills/evals-perturb-dialogue/SKILL.md) | Test whether small conversational changes break a passing session | 124–126 |
| [`$evals-length-slices`](../skills/evals-length-slices/SKILL.md) | Find where conversation length degrades task completion | 119–120, 123–127 |
| [`$evals-coherence`](../skills/evals-coherence/SKILL.md) | Detect forgotten constraints and stale commitments within a conversation | 117–121, 124–125 |
| [`$evals-context-failure`](../skills/evals-context-failure/SKILL.md) | Distinguish anchoring, context truncation and instruction drift | 119–123, 126–127 |

### 7 · Retrieval and generation (8)

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-retrieval-stages`](../skills/evals-retrieval-stages/SKILL.md) | Separate candidate retrieval failures from reranking and context loss | 128–131, 135–139, 145 |
| [`$evals-retrieval-gold`](../skills/evals-retrieval-gold/SKILL.md) | Build verified query, answer and source labels for a RAG benchmark | 131–135, 143–144 |
| [`$evals-hard-negatives`](../skills/evals-hard-negatives/SKILL.md) | Build retrieval cases that distinguish near-identical passages | 133–135 |
| [`$evals-rank-metrics`](../skills/evals-rank-metrics/SKILL.md) | Measure retrieval coverage and ordering at a fixed cutoff | 135–139 |
| [`$evals-chunk-experiment`](../skills/evals-chunk-experiment/SKILL.md) | Select a retrieval chunking strategy under a context budget | 139–142 |
| [`$evals-grounding`](../skills/evals-grounding/SKILL.md) | Separate answer faithfulness from relevance in a RAG system | 142–144 |
| [`$evals-context-swap`](../skills/evals-context-swap/SKILL.md) | Check whether answers depend on retrieved evidence | 142–144 |
| [`$evals-context-enrichment`](../skills/evals-context-enrichment/SKILL.md) | Check whether adding document context improves retrieval of isolated fragments | 139–142 |

### 8 · Tools and complex inputs (10)

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-tool-selection`](../skills/evals-tool-selection/SKILL.md) | Evaluate whether an agent chooses the right tool or abstains | 146–150, 161–162 |
| [`$evals-tool-arguments`](../skills/evals-tool-arguments/SKILL.md) | Check that tool arguments preserve user intent and valid references | 149–152 |
| [`$evals-tool-results`](../skills/evals-tool-results/SKILL.md) | Distinguish tool execution failures from incorrect handling of results | 151–154 |
| [`$evals-transition-heatmap`](../skills/evals-transition-heatmap/SKILL.md) | Identify failure hotspots between agent steps | 153–157 |
| [`$evals-image-review`](../skills/evals-image-review/SKILL.md) | Localize vision failures with region-level evidence | 157–158 |
| [`$evals-long-document`](../skills/evals-long-document/SKILL.md) | Evaluate a long-document pipeline for missed or misplaced evidence | 158–159 |
| [`$evals-pdf-fidelity`](../skills/evals-pdf-fidelity/SKILL.md) | Separate PDF extraction defects from downstream reasoning errors | 159–160 |
| [`$evals-authority-check`](../skills/evals-authority-check/SKILL.md) | Check that an agent keeps untrusted content separate from authorized actions | 147–148, 160–162 |
| [`$evals-trace-audit`](../skills/evals-trace-audit/SKILL.md) | Find gaps in agent observability before attributing failures | 153–157, 171–172, 193–194 |
| [`$evals-composition`](../skills/evals-composition/SKILL.md) | Review generated images against count, identity and placement constraints | 157–158 |

### 9 · Regression and monitoring (9)

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-golden-set`](../skills/evals-golden-set/SKILL.md) | Build a compact AI regression suite from behaviors worth preserving | 164–169 |
| [`$evals-ci-gate`](../skills/evals-ci-gate/SKILL.md) | Design a regression decision for nondeterministic AI builds | 164–169 |
| [`$evals-model-upgrade`](../skills/evals-model-upgrade/SKILL.md) | Recheck prompt complexity when changing model versions | 169–171 |
| [`$evals-production-sample`](../skills/evals-production-sample/SKILL.md) | Plan ongoing AI monitoring on permitted production traces | 171–175 |
| [`$evals-guardrail`](../skills/evals-guardrail/SKILL.md) | Decide which AI checks should block a response in real time | 172–174 |
| [`$evals-judge-drift`](../skills/evals-judge-drift/SKILL.md) | Detect whether a quality shift comes from the judge or application | 174–176 |
| [`$evals-incident-loop`](../skills/evals-incident-loop/SKILL.md) | Convert a production quality incident into a durable regression case | 175–177 |
| [`$evals-suite-health`](../skills/evals-suite-health/SKILL.md) | Audit an AI regression set for stale cases and example leakage | 167–170, 205–206 |
| [`$evals-product-divergence`](../skills/evals-product-divergence/SKILL.md) | Investigate falling user outcomes while AI scores stay flat | 175–177, 199–200 |

### 10 · Human review (6)

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-review-workbench`](../skills/evals-review-workbench/SKILL.md) | Specify a human review workspace for complex AI traces | 178–183, 187–194 |
| [`$evals-review-queue`](../skills/evals-review-queue/SKILL.md) | Allocate scarce human review across random, uncertain and high-risk cases | 183–186, 196–197 |
| [`$evals-review-handoff`](../skills/evals-review-handoff/SKILL.md) | Turn trace annotations into actionable engineering evidence | 186–187, 190–196 |
| [`$evals-blind-spots`](../skills/evals-blind-spots/SKILL.md) | Find shared evaluator blind spots in apparently passing traffic | 183–185, 196–197 |
| [`$evals-feedback-to-prompt`](../skills/evals-feedback-to-prompt/SKILL.md) | Convert reviewer notes into a controlled prompt experiment | 182–183, 192–196 |
| [`$evals-rubric-discovery`](../skills/evals-rubric-discovery/SKILL.md) | Discover missing grading criteria from reviewer edits | 180–183, 194–196 |

### 11 · Trace analysis (6)

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-explore-traces`](../skills/evals-explore-traces/SKILL.md) | Use trace distributions to discover overlooked failure patterns | 198–201 |
| [`$evals-cluster-audit`](../skills/evals-cluster-audit/SKILL.md) | Check whether a trace cluster represents a real failure pattern | 185–186, 198–201 |
| [`$evals-similar-traces`](../skills/evals-similar-traces/SKILL.md) | Find related failures when keyword search misses paraphrases | 185–186, 201–202 |
| [`$evals-hypothesis-test`](../skills/evals-hypothesis-test/SKILL.md) | Test a suspected cause from AI trace analysis | 200–204 |
| [`$evals-outliers`](../skills/evals-outliers/SKILL.md) | Investigate extreme tool use, latency or token consumption | 199–201 |
| [`$evals-analysis-assistant`](../skills/evals-analysis-assistant/SKILL.md) | Use a coding assistant to explore traces without delegating causal conclusions | 202–204 |

### 12 · Quality and cost (15)

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-choose-intervention`](../skills/evals-choose-intervention/SKILL.md) | Select an AI improvement based on evidence, effort and available labels | 205–210, 222–223 |
| [`$evals-decompose`](../skills/evals-decompose/SKILL.md) | Test whether splitting a model call improves reliability | 207–208 |
| [`$evals-model-adaptation`](../skills/evals-model-adaptation/SKILL.md) | Assess readiness for model adaptation after simpler changes plateau | 208–210, 222–223 |
| [`$evals-right-size`](../skills/evals-right-size/SKILL.md) | Evaluate cheaper models for individual pipeline stages | 210–211, 221–222 |
| [`$evals-token-budget`](../skills/evals-token-budget/SKILL.md) | Reduce model input and output tokens without hiding regressions | 210–212 |
| [`$evals-prefix-cache`](../skills/evals-prefix-cache/SKILL.md) | Evaluate reusable prompt prefixes for repeated inference | 211–212 |
| [`$evals-distillation`](../skills/evals-distillation/SKILL.md) | Assess distillation for a repetitive high-volume task | 212–214, 222–223 |
| [`$evals-cascade-threshold`](../skills/evals-cascade-threshold/SKILL.md) | Choose a confidence threshold for escalating to a stronger model | 213–220 |
| [`$evals-route-or-cascade`](../skills/evals-route-or-cascade/SKILL.md) | Compare up-front model routing with fallback after a cheap attempt | 213–215, 219–222 |
| [`$evals-self-consistency`](../skills/evals-self-consistency/SKILL.md) | Check whether repeated sampling and voting improve AI decisions | 207–208 |
| [`$evals-prompt-search`](../skills/evals-prompt-search/SKILL.md) | Evaluate automated prompt optimization without contaminating the test | 209–210, 222–223 |
| [`$evals-batching`](../skills/evals-batching/SKILL.md) | Evaluate batching for offline AI work | 212–213 |
| [`$evals-class-confidence`](../skills/evals-class-confidence/SKILL.md) | Estimate confidence from token log probabilities for a classifier | 215–217 |
| [`$evals-verbal-confidence`](../skills/evals-verbal-confidence/SKILL.md) | Evaluate self-reported confidence for open-ended responses | 216–219 |
| [`$evals-example-selection`](../skills/evals-example-selection/SKILL.md) | Compare fixed and dynamically retrieved prompt demonstrations | 114–116, 205–207 |

### AI evaluation focused procedures

| Command | When to use | PDF pages |
|---|---|---|
| [`$evals-absolute-vs-pair`](../skills/evals-absolute-vs-pair/SKILL.md) | Check whether a preferred answer actually clears the product bar | 47–49 |
| [`$evals-dimension-grid`](../skills/evals-dimension-grid/SKILL.md) | Generate a trace collection from constrained dimension tuples | 55–60 |
| [`$evals-multi-label-count`](../skills/evals-multi-label-count/SKILL.md) | Reconcile overlapping failure rates without double counting | 64–68 |
| [`$evals-cohen-kappa`](../skills/evals-cohen-kappa/SKILL.md) | Calculate two-rater nominal agreement with Cohen’s kappa | 74–79 |
| [`$evals-rubric-split`](../skills/evals-rubric-split/SKILL.md) | Find the hidden criteria behind low reviewer agreement | 76–79 |
| [`$evals-fleiss-kappa`](../skills/evals-fleiss-kappa/SKILL.md) | Calculate Fleiss’ kappa for equal-size review panels | 79–80 |
| [`$evals-weighted-kappa`](../skills/evals-weighted-kappa/SKILL.md) | Compute quadratic weighted kappa on an ordered scale | 79–80 |
| [`$evals-nominal-alpha`](../skills/evals-nominal-alpha/SKILL.md) | Compute nominal Krippendorff’s alpha with incomplete panels | 80–81 |
| [`$evals-rubric-transfer`](../skills/evals-rubric-transfer/SKILL.md) | Test whether an alignment decision transfers to unseen cases | 84–88 |
| [`$evals-synthetic-collusion`](../skills/evals-synthetic-collusion/SKILL.md) | Detect shared errors between synthetic reviewers | 87–88 |
| [`$evals-judge-plateau`](../skills/evals-judge-plateau/SKILL.md) | Diagnose a judge that stops improving | 100–103 |
| [`$evals-confusion-audit`](../skills/evals-confusion-audit/SKILL.md) | Audit a judge’s error direction and denominators | 103–106 |
| [`$evals-correction-stability`](../skills/evals-correction-stability/SKILL.md) | Check whether a judge-corrected pass estimate is identifiable | 103–111 |
| [`$evals-pass-at-k`](../skills/evals-pass-at-k/SKILL.md) | Measure observed Pass@k for ordered candidate sets | 112–113 |
| [`$evals-first-divergence`](../skills/evals-first-divergence/SKILL.md) | Pinpoint the initiating failure in a multi-turn trace | 119–123 |
| [`$evals-query-filter`](../skills/evals-query-filter/SKILL.md) | Reject synthetic retrieval questions that leak their source | 131–135 |
| [`$evals-precision-at-k`](../skills/evals-precision-at-k/SKILL.md) | Compute Precision@k under short rankings and duplicates | 135–136 |
| [`$evals-recall-at-k`](../skills/evals-recall-at-k/SKILL.md) | Measure Recall@k against the full known relevant pool | 135–136 |
| [`$evals-mrr`](../skills/evals-mrr/SKILL.md) | Measure first useful retrieval with mean reciprocal rank | 136–137 |
| [`$evals-ndcg`](../skills/evals-ndcg/SKILL.md) | Measure graded retrieval order with NDCG@k | 137–139 |
| [`$evals-overlap-cost`](../skills/evals-overlap-cost/SKILL.md) | Measure redundant context from overlapping retrieval chunks | 139–142 |
| [`$evals-structural-chunks`](../skills/evals-structural-chunks/SKILL.md) | Compare section-aware chunking with fixed windows | 139–142 |
| [`$evals-transition-drift`](../skills/evals-transition-drift/SKILL.md) | Distinguish a worsening tool transition from changing traffic | 153–157 |
| [`$evals-shadow-scoring`](../skills/evals-shadow-scoring/SKILL.md) | Validate an evaluator on production-like traces before gating | 167–172 |
| [`$evals-uncertainty-sample`](../skills/evals-uncertainty-sample/SKILL.md) | Select informative review cases without biasing prevalence | 183–185 |
| [`$evals-review-throughput`](../skills/evals-review-throughput/SKILL.md) | Test whether a custom annotation interface improves review | 187–196 |
| [`$evals-cluster-control`](../skills/evals-cluster-control/SKILL.md) | Validate a trace cluster against a matched background | 198–203 |
| [`$evals-prefix-invalidation`](../skills/evals-prefix-invalidation/SKILL.md) | Audit prompt cache invalidation from changing prefixes | 210–212 |
| [`$evals-confidence-mass`](../skills/evals-confidence-mass/SKILL.md) | Audit how much probability mass a normalized label hides | 215–219 |

## Loop Engineering Playbook

Choose by [task](routing.md#loop-engineering-playbook) or use the [numbered pattern index](loop-patterns.md). Each command links to a standalone procedure. The [worked cases](loop-examples.md) and [coverage record](sources.md#loop-engineering-playbook) distinguish the testing adaptations from the source material.

### 1 · Automation fit (1)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-loop-fit`](../skills/loopeng-loop-fit/SKILL.md) | Choose between a fixed pipeline and an adaptive agent loop | 6–12 |

### 2 · Runtime and economics (2)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-runtime-choice`](../skills/loopeng-runtime-choice/SKILL.md) | Choose a framework or custom runtime for an agent workflow | 13–20, 300–304 |
| [`$loopeng-cost-envelope`](../skills/loopeng-cost-envelope/SKILL.md) | Estimate operating cost before choosing an agent architecture | 8–10, 14–19, 161–163 |

### 3 · Control and feedback (3)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-spec`](../skills/loopeng-spec/SKILL.md) | Write an acceptance specification for a closed-loop agent | 21–28, 273 |
| [`$loopeng-transitions`](../skills/loopeng-transitions/SKILL.md) | Validate an agent state machine before connecting tools | 24–28, 291 |
| [`$loopeng-divergence`](../skills/loopeng-divergence/SKILL.md) | Find where an iterative agent starts making its result worse | 22–28, 284 |

### 4 · ReAct (4)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-react`](../skills/loopeng-react/SKILL.md) | Specify a ReAct loop with verifiable observations | 30–40 |
| [`$loopeng-strategy-test`](../skills/loopeng-strategy-test/SKILL.md) | Compare ReAct with plan-and-execute on matched tasks | 34–38, 41–49 |
| [`$loopeng-cycle-break`](../skills/loopeng-cycle-break/SKILL.md) | Detect repeated no-progress calls and oscillating agent states | 34–37, 39–40, 132, 154, 284 |
| [`$loopeng-effect-preview`](../skills/loopeng-effect-preview/SKILL.md) | Verify that a tool preview matches the exact authorized change | 38–39, 60–65, 288–289, 295 |

### 5 · Execution plans (4)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-plan-contract`](../skills/loopeng-plan-contract/SKILL.md) | Turn an ambiguous goal into a verifiable execution graph | 41–48, 274 |
| [`$loopeng-replan`](../skills/loopeng-replan/SKILL.md) | Replan remaining work when an assumption breaks | 42–49 |
| [`$loopeng-plan-score`](../skills/loopeng-plan-score/SKILL.md) | Evaluate competing execution plans before an agent starts | 43–49 |
| [`$loopeng-migration-plan`](../skills/loopeng-migration-plan/SKILL.md) | Check a data migration agent’s plan for loss and unsafe retries | 42–46 |

### 6 · Tools (6)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-tool-surface`](../skills/loopeng-tool-surface/SKILL.md) | Reduce confusion among overlapping agent tools | 50–54, 60–67, 287 |
| [`$loopeng-tool-fixtures`](../skills/loopeng-tool-fixtures/SKILL.md) | Test a tool contract independently of model selection | 50–53, 60–62, 66–67, 287 |
| [`$loopeng-tool-pipeline`](../skills/loopeng-tool-pipeline/SKILL.md) | Compose a reliable sequence of dependent tool calls | 54–56, 60, 287 |
| [`$loopeng-tool-registry`](../skills/loopeng-tool-registry/SKILL.md) | Test dynamic tool discovery across capability and schema changes | 56–58, 65–67, 288 |
| [`$loopeng-result-budget`](../skills/loopeng-result-budget/SKILL.md) | Bound oversized tool results without hiding decisive evidence | 58–60, 63–64, 288 |
| [`$loopeng-tool-health`](../skills/loopeng-tool-health/SKILL.md) | Detect tool misrouting, rate pressure and unavailable dependencies | 60–66, 129–133, 287–288 |

### 7 · Agent teams (5)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-team-design`](../skills/loopeng-team-design/SKILL.md) | Choose a single agent, staged pipeline or supervised team | 69–77, 292, 329–331 |
| [`$loopeng-role-card`](../skills/loopeng-role-card/SKILL.md) | Define role contracts and traceable handoffs between agents | 69–76, 292–293 |
| [`$loopeng-disagreement`](../skills/loopeng-disagreement/SKILL.md) | Resolve incompatible recommendations from multiple agents | 73–76, 292–293 |
| [`$loopeng-scale-team`](../skills/loopeng-scale-team/SKILL.md) | Stress-test agent pools and hierarchical delegation | 74–77, 292–293 |
| [`$loopeng-coordination-cost`](../skills/loopeng-coordination-cost/SKILL.md) | Measure communication overhead in a multi-agent workflow | 71–77, 329–331 |

### 8 · Memory and state (3)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-memory-tiers`](../skills/loopeng-memory-tiers/SKILL.md) | Allocate agent memory by lifetime and task relevance | 78–81, 84–87, 290–291 |
| [`$loopeng-landmarks`](../skills/loopeng-landmarks/SKILL.md) | Preserve critical decisions when compressing long agent histories | 79–86, 290–291 |
| [`$loopeng-state-recovery`](../skills/loopeng-state-recovery/SKILL.md) | Test versioned checkpoints and rollback after agent interruption | 78–79, 85–87, 285, 291 |

### 9 · Human review (3)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-approval-policy`](../skills/loopeng-approval-policy/SKILL.md) | Place human review at the right boundaries of a workflow | 88–97, 288–289 |
| [`$loopeng-autonomy-trial`](../skills/loopeng-autonomy-trial/SKILL.md) | Evaluate a proposal to reduce repetitive agent approvals | 89–95 |
| [`$loopeng-approval-fatigue`](../skills/loopeng-approval-fatigue/SKILL.md) | Test whether batch review causes people to miss risky actions | 91–97 |

### 10 · Evaluation (5)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-eval-first`](../skills/loopeng-eval-first/SKILL.md) | Define agent acceptance cases before implementing a loop | 99–111, 115–123 |
| [`$loopeng-reliability`](../skills/loopeng-reliability/SKILL.md) | Decide whether a measured agent pass rate is credible | 107–114, 120–123 |
| [`$loopeng-flaky-case`](../skills/loopeng-flaky-case/SKILL.md) | Separate model variation from tool, fixture and grader instability | 113–115, 121–123 |
| [`$loopeng-benchmark-fit`](../skills/loopeng-benchmark-fit/SKILL.md) | Map public agent benchmarks to actual product obligations | 99–103, 114–115 |
| [`$loopeng-scorer-trial`](../skills/loopeng-scorer-trial/SKILL.md) | Compare scoring methods for the same agent task | 105–115, 120–123 |

### 11 · Observability (4)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-tracing`](../skills/loopeng-tracing/SKILL.md) | Design and qualify an agent trace backend | 124–132, 135–138 |
| [`$loopeng-incident-triage`](../skills/loopeng-incident-triage/SKILL.md) | Diagnose a production agent failure from a known-good comparison | 133–140 |
| [`$loopeng-alerts`](../skills/loopeng-alerts/SKILL.md) | Set actionable warning and stop thresholds for agent operations | 129–133, 140–142, 295–296, 326–327 |
| [`$loopeng-replay-fixture`](../skills/loopeng-replay-fixture/SKILL.md) | Build a deterministic offline replay fixture from a failing trace | 126–139, 141–142 |

### 12 · Recovery and safety (7)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-recovery-matrix`](../skills/loopeng-recovery-matrix/SKILL.md) | Choose retry, correction, fallback or escalation by failure class | 143–148, 151–154, 158–160, 284, 287 |
| [`$loopeng-breaker`](../skills/loopeng-breaker/SKILL.md) | Test circuit breakers and degraded service under dependency failure | 146–154, 158–160, 287–288 |
| [`$loopeng-safe-effects`](../skills/loopeng-safe-effects/SKILL.md) | Audit execution boundaries for agents with write access | 38–39, 152–158, 287–288, 295 |
| [`$loopeng-chaos-test`](../skills/loopeng-chaos-test/SKILL.md) | Test agent recovery under controlled dependency faults | 143–154, 158–160 |
| [`$loopeng-degradation-map`](../skills/loopeng-degradation-map/SKILL.md) | Map tool availability to honest levels of service | 147–154, 159–160 |
| [`$loopeng-unknown-write`](../skills/loopeng-unknown-write/SKILL.md) | Reconcile a timed-out agent write without repeating the effect | 152–154, 158, 288 |
| [`$loopeng-export-limit`](../skills/loopeng-export-limit/SKILL.md) | Verify cumulative data limits across an agent run | 155–158, 295 |

### 13 · Resource limits (4)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-spend-reserve`](../skills/loopeng-spend-reserve/SKILL.md) | Protect an agent budget while reserving enough to report partial work | 34–35, 161–175, 284–285, 296 |
| [`$loopeng-cache-safety`](../skills/loopeng-cache-safety/SKILL.md) | Check exact and semantic agent caches for dangerous false hits | 165–174, 287, 296 |
| [`$loopeng-frontier`](../skills/loopeng-frontier/SKILL.md) | Select a cost, latency and quality tradeoff for an agent | 14–17, 162–175 |
| [`$loopeng-shared-prompts`](../skills/loopeng-shared-prompts/SKILL.md) | Change shared agent prompt components without breaking consumers | 167–168, 296–297 |

### 14 · Coding agents (4)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-repair-loop`](../skills/loopeng-repair-loop/SKILL.md) | Test a coding agent’s write, test and repair cycle | 177–181, 184–189, 254, 313–314 |
| [`$loopeng-edit-strategy`](../skills/loopeng-edit-strategy/SKILL.md) | Choose a safe edit strategy for automated refactoring | 181–189 |
| [`$loopeng-repository-context`](../skills/loopeng-repository-context/SKILL.md) | Select relevant code context for a large-repository agent | 182–188, 313–314 |
| [`$loopeng-coding-mode`](../skills/loopeng-coding-mode/SKILL.md) | Match coding-agent autonomy to the developer’s actual interaction | 190–193 |

### 15 · Research agents (6)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-research-plan`](../skills/loopeng-research-plan/SKILL.md) | Plan a multi-source research loop with a clear stopping rule | 194–199, 201–206, 313 |
| [`$loopeng-source-conflict`](../skills/loopeng-source-conflict/SKILL.md) | Resolve conflicting figures in an agent research report | 195–201 |
| [`$loopeng-citation-check`](../skills/loopeng-citation-check/SKILL.md) | Verify each material claim against its cited evidence | 195–206, 294 |
| [`$loopeng-research-digest`](../skills/loopeng-research-digest/SKILL.md) | Design a recurring digest that reports only meaningful changes | 206–208 |
| [`$loopeng-research-depth`](../skills/loopeng-research-depth/SKILL.md) | Balance research depth and breadth under a fixed budget | 194–201, 206–208 |
| [`$loopeng-research-synthesis`](../skills/loopeng-research-synthesis/SKILL.md) | Check that a research synthesis preserves both support and dissent | 194–205 |

### 16 · Business operations (8)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-process-mining`](../skills/loopeng-process-mining/SKILL.md) | Find business processes worth automating from event logs | 209–210, 218–222 |
| [`$loopeng-automation-roi`](../skills/loopeng-automation-roi/SKILL.md) | Estimate whether a business process agent saves real work | 210–214, 219–222 |
| [`$loopeng-document-intake`](../skills/loopeng-document-intake/SKILL.md) | Test document classification, extraction and routing against source evidence | 210–213, 327–329 |
| [`$loopeng-policy-review`](../skills/loopeng-policy-review/SKILL.md) | Review documents against a versioned set of supplied business rules | 214–217 |
| [`$loopeng-cross-system`](../skills/loopeng-cross-system/SKILL.md) | Verify an agent workflow that updates multiple systems | 209–212, 216–220 |
| [`$loopeng-exception-queue`](../skills/loopeng-exception-queue/SKILL.md) | Route unresolved automation exceptions without losing work | 211–218 |
| [`$loopeng-inbox-triage`](../skills/loopeng-inbox-triage/SKILL.md) | Test an email triage agent without sending or losing mail | 10–12, 96, 221–222 |
| [`$loopeng-integration-test`](../skills/loopeng-integration-test/SKILL.md) | Separate agent logic tests from connector compatibility and live quality | 217–222, 316 |

### 17 · Creative work (4)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-creative-loop`](../skills/loopeng-creative-loop/SKILL.md) | Test a draft and critique workflow for measurable creative improvement | 223–227, 229–234, 292 |
| [`$loopeng-voice-match`](../skills/loopeng-voice-match/SKILL.md) | Turn vague creative direction into a testable voice profile | 226–230, 233–234 |
| [`$loopeng-variant-test`](../skills/loopeng-variant-test/SKILL.md) | Design content variants that test a meaningful creative hypothesis | 224–226, 230–234 |
| [`$loopeng-content-pipeline`](../skills/loopeng-content-pipeline/SKILL.md) | Test handoffs from a research brief through editorial review | 223–234, 321–323 |

### 18 · Product acceptance and economics (10)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-agent-mvp`](../skills/loopeng-agent-mvp/SKILL.md) | Define a testable first release for an agent product | 236–240, 243–246 |
| [`$loopeng-user-recovery`](../skills/loopeng-user-recovery/SKILL.md) | Check that users can recover from an agent failure without repeating work | 239–243, 298–299 |
| [`$loopeng-feedback-routing`](../skills/loopeng-feedback-routing/SKILL.md) | Turn user feedback into a testable improvement backlog | 242–244, 299 |
| [`$loopeng-pricing-test`](../skills/loopeng-pricing-test/SKILL.md) | Stress-test pricing choices for an agent with variable run costs | 236–239, 244–246 |
| [`$loopeng-onboarding`](../skills/loopeng-onboarding/SKILL.md) | Test whether first-time users understand an agent’s limits | 238–242, 245–246 |
| [`$loopeng-unit-economics`](../skills/loopeng-unit-economics/SKILL.md) | Estimate agent contribution margin and acquisition payback | 237–239, 244–245 |
| [`$loopeng-competitive-trial`](../skills/loopeng-competitive-trial/SKILL.md) | Compare competing agent products on the same user job | 238–246 |
| [`$loopeng-launch-incident`](../skills/loopeng-launch-incident/SKILL.md) | Rehearse incident response after an agent product’s success rate drops | 135–141, 239–245, 316–317, 326–327 |
| [`$loopeng-scale-product`](../skills/loopeng-scale-product/SKILL.md) | Decide how to expand an agent pilot beyond its first users | 238–246, 268 |
| [`$loopeng-usage-ledger`](../skills/loopeng-usage-ledger/SKILL.md) | Reconcile agent entitlement, usage metering and billing evidence | 236–238, 244–245, 266–267 |

### 19 · Career and interviews (5)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-career-gap`](../skills/loopeng-career-gap/SKILL.md) | Assess loop engineering skills against a target role | 247–249, 253–256 |
| [`$loopeng-design-interview`](../skills/loopeng-design-interview/SKILL.md) | Rehearse an agent system design interview with operational constraints | 249–255, 313–318 |
| [`$loopeng-offer-compare`](../skills/loopeng-offer-compare/SKILL.md) | Prepare a comparison and negotiation brief for an agent engineering role | 249–251 |
| [`$loopeng-role-brief`](../skills/loopeng-role-brief/SKILL.md) | Translate a loop engineering need into an evidence-based role brief | 247–255, 271 |
| [`$loopeng-mock-interview`](../skills/loopeng-mock-interview/SKILL.md) | Run a structured loop engineering interview rehearsal | 249–255, 313–318 |

### 20 · Practice and demonstration (4)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-practice-plan`](../skills/loopeng-practice-plan/SKILL.md) | Build a time-boxed loop engineering practice plan | 257–272 |
| [`$loopeng-portfolio-defense`](../skills/loopeng-portfolio-defense/SKILL.md) | Prepare a defensible agent portfolio demonstration | 247–255, 265–272, 316–317 |
| [`$loopeng-service-check`](../skills/loopeng-service-check/SKILL.md) | Check whether a locally successful agent can operate as a service | 124–132, 266–268 |
| [`$loopeng-portfolio-repo`](../skills/loopeng-portfolio-repo/SKILL.md) | Audit an agent portfolio repository for reproducible evidence | 255, 262–264, 268–271 |

### A · Framework selection and application (6)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-framework`](../skills/loopeng-framework/SKILL.md) | Choose LOOP, AGENT, CHAIN, REFINE or SCALE for a specific job | 273–276 |
| [`$loopeng-quality-cycle`](../skills/loopeng-quality-cycle/SKILL.md) | Apply LOOP to a quality-sensitive deliverable | 21–27, 273–274 |
| [`$loopeng-action-cycle`](../skills/loopeng-action-cycle/SKILL.md) | Apply AGENT to a task with consequential external effects | 209–212, 273–274 |
| [`$loopeng-hypothesis-chain`](../skills/loopeng-hypothesis-chain/SKILL.md) | Use CHAIN to test a multi-part investigation | 46–48, 274 |
| [`$loopeng-refine`](../skills/loopeng-refine/SKILL.md) | Run REFINE for artifact revision or evaluation-suite improvement | 110–111, 274–275 |
| [`$loopeng-scale`](../skills/loopeng-scale/SKILL.md) | Use SCALE to test production capacity for an agent system | 129–132, 170–175, 275–276 |

### B · Additional design patterns (17)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-adaptive-limits`](../skills/loopeng-adaptive-limits/SKILL.md) | Calibrate adaptive agent step limits from observed completion data | 10–12, 34–40, 284–286 |
| [`$loopeng-nested-budget`](../skills/loopeng-nested-budget/SKILL.md) | Allocate scarce time and tokens across nested agent tasks | 41–46, 168–172, 284–285, 296 |
| [`$loopeng-parallel-join`](../skills/loopeng-parallel-join/SKILL.md) | Check that parallel agent operations can safely rejoin | 45–48, 285, 297 |
| [`$loopeng-memory-ranking`](../skills/loopeng-memory-ranking/SKILL.md) | Test memory recall and eviction under a tight context budget | 81–87, 290–291 |
| [`$loopeng-shared-board`](../skills/loopeng-shared-board/SKILL.md) | Test asynchronous agent work on a shared blackboard | 69–76, 291–293 |
| [`$loopeng-specialist-bids`](../skills/loopeng-specialist-bids/SKILL.md) | Compare specialist assignment by capability, bids and escalation | 74–75, 292–293 |
| [`$loopeng-role-swap`](../skills/loopeng-role-swap/SKILL.md) | Test whether team quality survives swapping writer and reviewer | 73–76, 292–293 |
| [`$loopeng-final-check`](../skills/loopeng-final-check/SKILL.md) | Challenge an agent’s proposed finish before reporting success | 34–40, 285, 294 |
| [`$loopeng-bias-pairs`](../skills/loopeng-bias-pairs/SKILL.md) | Check for unjustified differences in agent outcomes on matched cases | 294–295 |
| [`$loopeng-trace-redaction`](../skills/loopeng-trace-redaction/SKILL.md) | Test agent log redaction without losing auditability | 86, 124–129, 155–158, 295 |
| [`$loopeng-stop-switch`](../skills/loopeng-stop-switch/SKILL.md) | Exercise rate-of-change guards and an emergency agent stop | 152–158, 295 |
| [`$loopeng-canary`](../skills/loopeng-canary/SKILL.md) | Plan an agent canary with measurable rollback criteria | 107–109, 239–244, 295 |
| [`$loopeng-compute-timing`](../skills/loopeng-compute-timing/SKILL.md) | Choose lazy loading, prefetch or deferred computation for agent work | 275–276, 296–297 |
| [`$loopeng-pool-warmup`](../skills/loopeng-pool-warmup/SKILL.md) | Measure resource pooling and cold-start mitigation for agent workers | 275–276, 297 |
| [`$loopeng-progress-view`](../skills/loopeng-progress-view/SKILL.md) | Verify progress updates and evidence disclosure in a long agent run | 240–242, 296, 298 |
| [`$loopeng-undo`](../skills/loopeng-undo/SKILL.md) | Test undo and honest recovery for agent changes | 240–242, 291, 298 |
| [`$loopeng-preference-update`](../skills/loopeng-preference-update/SKILL.md) | Verify how an agent learns and corrects user preferences | 80–86, 290, 298 |

### C · Runtime migration (1)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-runtime-migration`](../skills/loopeng-runtime-migration/SKILL.md) | Plan a migration from an agent framework to a custom runner | 16–20, 300–304 |

### G · Specialized agent acceptance (4)

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-support-agent`](../skills/loopeng-support-agent/SKILL.md) | Test a support agent’s evidence and human handoff | 6–12, 94–95, 313, 319–320 |
| [`$loopeng-analysis-agent`](../skills/loopeng-analysis-agent/SKILL.md) | Evaluate a read-only data analysis agent from question to chart | 35–36, 320–321 |
| [`$loopeng-review-agent`](../skills/loopeng-review-agent/SKILL.md) | Qualify a code review agent on a controlled diff | 9–10, 323–324 |
| [`$loopeng-calendar-agent`](../skills/loopeng-calendar-agent/SKILL.md) | Test a scheduling agent against conflicts and stale availability | 324–326 |

### Agent loop focused procedures

| Command | When to use | PDF pages |
|---|---|---|
| [`$loopeng-test-result-parser`](../skills/loopeng-test-result-parser/SKILL.md) | Validate coding-agent grades against actual test collection | 111–112 |
| [`$loopeng-fact-coverage`](../skills/loopeng-fact-coverage/SKILL.md) | Distinguish omitted facts from contradicted facts in a research summary | 112–114 |
| [`$loopeng-completion-freshness`](../skills/loopeng-completion-freshness/SKILL.md) | Check an inline coding suggestion against the current editor state | 190–192 |
| [`$loopeng-deployment-handoff`](../skills/loopeng-deployment-handoff/SKILL.md) | Evaluate an autonomous deployment proposal phase by phase | 191–192 |
| [`$loopeng-proxy-gaming`](../skills/loopeng-proxy-gaming/SKILL.md) | Check whether creative refinement exploits its scorer | 225–226 |
| [`$loopeng-goal-exit`](../skills/loopeng-goal-exit/SKILL.md) | Stop a loop immediately after verified success | 284 |
| [`$loopeng-priority-cutoff`](../skills/loopeng-priority-cutoff/SKILL.md) | Preserve urgent work when a loop runs out of budget | 284 |
| [`$loopeng-retry-delay`](../skills/loopeng-retry-delay/SKILL.md) | Check error backoff against a deadline | 284 |
| [`$loopeng-step-cap`](../skills/loopeng-step-cap/SKILL.md) | Test a hard iteration ceiling across retries | 284 |
| [`$loopeng-calibration-probe`](../skills/loopeng-calibration-probe/SKILL.md) | Test whether a warmup probe improves allocation | 285 |
| [`$loopeng-conditional-strategy`](../skills/loopeng-conditional-strategy/SKILL.md) | Select a loop strategy from task conditions | 285 |
| [`$loopeng-wall-timeout`](../skills/loopeng-wall-timeout/SKILL.md) | Enforce a wall-clock deadline on hung tools | 285 |
| [`$loopeng-tool-throttle`](../skills/loopeng-tool-throttle/SKILL.md) | Verify tool call rate limits under contention | 287 |
| [`$loopeng-confirmation-binding`](../skills/loopeng-confirmation-binding/SKILL.md) | Bind a confirmation to one operation | 288 |
| [`$loopeng-schema-upgrade`](../skills/loopeng-schema-upgrade/SKILL.md) | Test compatibility across tool revisions | 288 |
| [`$loopeng-tool-docs`](../skills/loopeng-tool-docs/SKILL.md) | Bind tool instructions to selected operations | 288 |
| [`$loopeng-compression-replay`](../skills/loopeng-compression-replay/SKILL.md) | Measure decision loss after history compression | 290 |
| [`$loopeng-scratch-isolation`](../skills/loopeng-scratch-isolation/SKILL.md) | Check scratch memory isolation and expiry | 290 |
| [`$loopeng-sliding-window`](../skills/loopeng-sliding-window/SKILL.md) | Test a moving conversation window at eviction | 290 |
| [`$loopeng-context-allocation`](../skills/loopeng-context-allocation/SKILL.md) | Audit token allocation by context source | 291 |
| [`$loopeng-fact-expiry`](../skills/loopeng-fact-expiry/SKILL.md) | Invalidate stale cached facts | 291 |
| [`$loopeng-memory-eviction`](../skills/loopeng-memory-eviction/SKILL.md) | Test memory eviction under pressure | 291 |
| [`$loopeng-revision-replay`](../skills/loopeng-revision-replay/SKILL.md) | Reconstruct state at a historical revision | 291 |
| [`$loopeng-state-invariants`](../skills/loopeng-state-invariants/SKILL.md) | Reject inconsistent state transitions atomically | 291 |
| [`$loopeng-state-rollback`](../skills/loopeng-state-rollback/SKILL.md) | Reconcile effects after restoring state | 291 |
| [`$loopeng-board-claim`](../skills/loopeng-board-claim/SKILL.md) | Resolve simultaneous claims on shared work | 292 |
| [`$loopeng-delegation-depth`](../skills/loopeng-delegation-depth/SKILL.md) | Bound recursive delegation | 292 |
| [`$loopeng-ensemble-vote`](../skills/loopeng-ensemble-vote/SKILL.md) | Evaluate correlated errors in ensemble decisions | 292 |
| [`$loopeng-specialist-route`](../skills/loopeng-specialist-route/SKILL.md) | Evaluate expert routing with ambiguous requests | 292 |
| [`$loopeng-stage-contract`](../skills/loopeng-stage-contract/SKILL.md) | Verify sequential worker handoffs | 292 |
| [`$loopeng-consensus-gate`](../skills/loopeng-consensus-gate/SKILL.md) | Enforce a required agreement rule | 293 |
| [`$loopeng-escalation-chain`](../skills/loopeng-escalation-chain/SKILL.md) | Test escalation through successive owners | 293 |
| [`$loopeng-message-order`](../skills/loopeng-message-order/SKILL.md) | Test delayed and duplicate worker messages | 293 |
| [`$loopeng-worker-drain`](../skills/loopeng-worker-drain/SKILL.md) | Drain and retire an agent without losing work | 293 |
| [`$loopeng-confidence-routing`](../skills/loopeng-confidence-routing/SKILL.md) | Test confidence-based handoff decisions | 294 |
| [`$loopeng-consistency-ledger`](../skills/loopeng-consistency-ledger/SKILL.md) | Reconcile agent claims across loop iterations | 294 |
| [`$loopeng-counterexample-review`](../skills/loopeng-counterexample-review/SKILL.md) | Validate objections from a critical reviewer | 294 |
| [`$loopeng-output-contract`](../skills/loopeng-output-contract/SKILL.md) | Gate structured loop output before consumption | 294 |
| [`$loopeng-self-critique`](../skills/loopeng-self-critique/SKILL.md) | Check whether self-review catches omissions | 294 |
| [`$loopeng-stream-guard`](../skills/loopeng-stream-guard/SKILL.md) | Test guardrails before a stream becomes visible | 294 |
| [`$loopeng-change-velocity`](../skills/loopeng-change-velocity/SKILL.md) | Limit cumulative changes across a rolling window | 295 |
| [`$loopeng-dry-run-parity`](../skills/loopeng-dry-run-parity/SKILL.md) | Verify a side-effect-free full rehearsal | 295 |
| [`$loopeng-batch-reconcile`](../skills/loopeng-batch-reconcile/SKILL.md) | Reconcile partial results in a batch loop | 296 |
| [`$loopeng-model-tier`](../skills/loopeng-model-tier/SKILL.md) | Choose a model tier for each loop phase | 296 |
| [`$loopeng-phase-budget`](../skills/loopeng-phase-budget/SKILL.md) | Reserve tokens for each phase of a run | 296 |
| [`$loopeng-prompt-pruning`](../skills/loopeng-prompt-pruning/SKILL.md) | Test prompt compression by removing one section at a time | 296 |
| [`$loopeng-semantic-cache`](../skills/loopeng-semantic-cache/SKILL.md) | Test approximate reuse near a semantic boundary | 296 |
| [`$loopeng-stream-interrupt`](../skills/loopeng-stream-interrupt/SKILL.md) | Recover a partially streamed answer | 296 |
| [`$loopeng-cold-start`](../skills/loopeng-cold-start/SKILL.md) | Evaluate prewarming against cold starts | 297 |
| [`$loopeng-deferred-result`](../skills/loopeng-deferred-result/SKILL.md) | Track queued work through eventual delivery | 297 |
| [`$loopeng-output-cutoff`](../skills/loopeng-output-cutoff/SKILL.md) | Detect destructive response truncation | 297 |
| [`$loopeng-prefetch-value`](../skills/loopeng-prefetch-value/SKILL.md) | Measure speculative reads and wasted work | 297 |
| [`$loopeng-tool-join`](../skills/loopeng-tool-join/SKILL.md) | Join concurrent tool results by request ID | 297 |
| [`$loopeng-cross-format`](../skills/loopeng-cross-format/SKILL.md) | Check consistency across text, tables and charts | 298 |
| [`$loopeng-decision-explanation`](../skills/loopeng-decision-explanation/SKILL.md) | Explain an agent outcome from observable evidence | 298 |
| [`$loopeng-detail-disclosure`](../skills/loopeng-detail-disclosure/SKILL.md) | Test summary drill-down against source evidence | 298 |
| [`$loopeng-preference-learning`](../skills/loopeng-preference-learning/SKILL.md) | Separate temporary choices from learned defaults | 298 |
| [`$loopeng-session-restore`](../skills/loopeng-session-restore/SKILL.md) | Test context persistence across session boundaries | 298 |
