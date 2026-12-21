# Product Acceptance

A Codex toolkit for turning a product brief, design, or existing application into a project-specific acceptance tracker. Define what a product must do, how it should handle failure and recovery, and what evidence a reviewer needs before release.

Use it for native and web apps, services, internal tools, and AI-operated products.

Start with `$product-acceptance`. The [command catalog](references/catalog.md) contains 112 BDD workflows, 53 ISTQB-informed testing workflows, 94 [Modern Software Testing Techniques workflows](references/catalog.md#modern-software-testing-techniques), 129 [Evals for AI Engineers workflows](references/catalog.md#evals-for-ai-engineers), 178 [Loop Engineering workflows](references/catalog.md#loop-engineering-playbook) and seven companion skills. With the main runner that makes 574 commands. See the [routing guide](references/routing.md) and [extraction notes](references/sources.md).

## Focused acceptance checks

The [deeper extraction](references/sources.md#deeper-extraction) adds 145 commands with worked checks. All [100 numbered agent patterns](references/loop-patterns.md) have distinct destinations. The [offline calculators](references/calculators.md) include runnable JSON examples.

| When you need to… | Try |
|---|---|
| Separate specified rules from features ready to release | [`$bdd-readiness-matrix`](skills/bdd-readiness-matrix/SKILL.md) |
| Catch an exit tested without its preceding edits | [`$mst-loop-order`](skills/mst-loop-order/SKILL.md) and [transition witnesses](references/calculators.md#transitions) |
| Measure reviewer agreement on incomplete panels | [`$evals-nominal-alpha`](skills/evals-nominal-alpha/SKILL.md) |
| Find a retry after a loop has exhausted its cap | [`$loopeng-step-cap`](skills/loopeng-step-cap/SKILL.md) |

## Install for Codex

Clone this repository to a location you want to keep, then link it into your Codex skills directory.

```bash
git clone https://github.com/jpoindexter/product-acceptance.git
cd product-acceptance
python3 scripts/install.py
```

The installer links this checkout into `$CODEX_HOME/skills` (default `~/.codex/skills`). It reuses identical existing companions and stops before creating links on conflicting installations. Rerun after pulling updates to discover new commands. Keep this checkout in place.

Open a new Codex turn and invoke `$product-acceptance`. The skill also supports agents that can read a local `SKILL.md` and run Python 3.9 or later.

## Example prompts

```text
$product-acceptance Build release acceptance criteria for this app from its
brief, existing screens and implementation. Prioritize the first useful journey.

$product-acceptance Audit our existing acceptance tracker against the actual
product. Preserve its IDs and show missing journeys and recovery paths.
```

### Try one technique

```text
$bdd-example-map Find unresolved rules when two people edit a draft offline.
$istqb-states Check how saving, conflict resolution, retry and discard interact.
$bdd-release-evidence Compare our promised journeys with evidence for build 42.
```

For a complete review, ask `$product-acceptance` to select the relevant procedures. A request to write criteria authorizes no live testing, external writes or release.

### Modern testing examples

```text
$product-acceptance Model our offline edits and identify missed retry paths.
$mst-all-transition-plus Check the loops that can happen before a draft is submitted.
$mst-four-point Test a threshold of 12 with integer quantities and a strict greater-than rule.
$mst-delta-debug Reduce an input that reliably breaks our local importer.
```

See the [worked examples](references/modern-examples.md) for what the checks should distinguish. Existing installations can run `python3 scripts/install.py` from the updated checkout.

### AI evaluation examples

```text
$product-acceptance Audit our AI assistant from the supplied traces and draft release checks.
$evals-open-code Find the first observable failure in each conversation.
$evals-calibrate-judge Compare the grader with independent human labels.
$evals-transition-heatmap Find the step where tool workflows first fail.
```

Use the [AI evaluation selector](references/routing.md#evals-for-ai-engineers) to choose a procedure. The [worked cases](references/evals-examples.md) cover judge errors, retrieval, tool use and model escalation. These are instructions for an agent. The installer does not connect to a model or upload traces.

### Agent loops

```text
$product-acceptance Audit an agent that resumes work after a timeout.
$loopeng-spec Turn our goal into a bounded loop with independent checks.
$loopeng-unknown-write Determine whether we can safely retry the interrupted action.
$loopeng-spend-reserve Check that parallel jobs leave enough budget to report results.
```

The [loop selector](references/routing.md#loop-engineering-playbook) covers the 2026 playbook. Find [all 100 numbered patterns](references/loop-patterns.md), [worked checks](references/loop-examples.md) and [source coverage](references/sources.md#loop-engineering-playbook). The skills guide design and testing. Installing them does not create background jobs, grant tools or enforce runtime limits.

## Coverage

Choose the areas that apply to the product. Record the reason and revisit trigger for deferred areas. Add product-specific areas as needed.

| Area | What to consider |
|---|---|
| ENTRY | Discovery and first value |
| SETUP | Onboarding and returning setup |
| IDENTITY | Sign-in, recovery and sign-out |
| ROLES | Permissions and delegation |
| CORE | Primary user journeys |
| INPUT | Valid, invalid and duplicate input |
| CHANGE | Editing, undo, cancellation and conflicts |
| FIND | Search, navigation and empty results |
| RETURN | Restart, interruption and persistence |
| RECOVER | Offline use, failures and retries |
| ACCESS | Accessibility and assistive technology |
| DISPLAY | Devices, layouts and appearance |
| SPEED | Performance and load |
| DATA | Privacy, consent, retention and deletion |
| SHARING | Collaboration and handoffs |
| MESSAGES | Notifications and delivery |
| CONNECT | Integrations and revoked access |
| AUTOMATE | Triggers, pauses and duplicate effects |
| AI | Agent evidence, uncertainty and independent checks |
| BUDGET | Spend limits, reservations and fallback |
| SELL | Pricing, trials, payment and entitlements |
| LOCAL | Language, units and regional settings |
| SUPPORT | Help, issues and follow-up |
| RELEASE | Candidate review, release and rollback |
| EXIT | Safe departure and protected data |
| OUTCOME | Observable customer value |

See [coverage guide](references/coverage.md) and [writing rules](references/writing.md) for guidance on adapting the template and writing falsifiable checks.

## Command-line workflow

The bundled script uses only the Python standard library.

```bash
python3 scripts/accept.py new "Example app" /path/to/project/acceptance
python3 scripts/accept.py render /path/to/project/acceptance
python3 scripts/accept.py check /path/to/project/acceptance
```

Create the acceptance directory once. Record each source obligation in requirements.csv before drafting checks. Follow the [worked example](references/writing.md#trace-requirements-before-writing-checks) to populate the CSVs. Legacy trackers without a register still work with free-text sources and report the limitation. Render the Markdown report whenever the source files change. The checker reports unlinked included requirements, unknown references, unresolved coverage decisions, invalid or incomplete check rows, missing paths, and stale Markdown.

| File in the generated pack | Purpose |
|---|---|
| `brief.md` | Product scope, people, decisions, sources and evidence setup |
| `coverage.csv` | Scope decisions for each relevant area |
| `requirements.csv` | Stable requirement IDs, source revisions, scope and rationale |
| `checks.csv` | Editable acceptance criteria and evidence tracker |
| `acceptance-criteria.md` | Generated, readable acceptance report |

An empty pack starts with open scope decisions. A project is ready for release consideration when its actual intended journeys have been exercised against the required candidate and the designated reviewer has evaluated the evidence. Passing the structural checker establishes that the documented checks have the required shape.

Generated test data and evidence belong in the product's own workspace.

## Repository contents

- [SKILL.md](SKILL.md) — agent instructions and workflow
- [assets/brief.md](assets/brief.md) — brief template
- [assets/areas.csv](assets/areas.csv) — 26 coverage areas
- [references/coverage.md](references/coverage.md) — coverage guide
- [references/writing.md](references/writing.md) — check writing and revision rules
- [scripts/accept.py](scripts/accept.py) — create, render and validate acceptance packs

## Verification

Run `python3 -m unittest discover -s tests` from the checkout. Tests use disposable directories. The checker cannot detect a promise absent from the source register, validate the meaning of a link, authenticate evidence or approve a release.
