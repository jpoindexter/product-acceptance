# Product Acceptance

A reusable agent skill for turning a product brief, design, or existing application into a project-specific acceptance tracker. Define what a product must do, how it should handle failure and recovery, and what evidence a reviewer needs before release.

Use it for native and web apps, services, internal tools, and AI-operated products.

## Install for Codex

Clone this repository to a location you want to keep, then link it into your Codex skills directory.

```bash
git clone https://github.com/jpoindexter/product-acceptance.git
cd product-acceptance
skill_root="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skill_root"
ln -s "$(pwd -P)" "$skill_root/product-acceptance"
```

Open a new Codex turn and invoke `$product-acceptance`. The skill also supports agents that can read a local `SKILL.md` and run Python 3.9 or later.

## Example prompts

```text
$product-acceptance Build release acceptance criteria for this app from its
brief, existing screens and implementation. Prioritize the first useful journey.

$product-acceptance Audit our existing acceptance tracker against the actual
product. Preserve its IDs and show missing journeys and recovery paths.
```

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

Create the acceptance directory once, then update the brief and CSVs. Render the Markdown report whenever the source files change. The checker reports unresolved coverage decisions, invalid or incomplete check rows, missing paths, and stale Markdown.

| File in the generated pack | Purpose |
|---|---|
| `brief.md` | Product scope, people, decisions, sources and evidence setup |
| `coverage.csv` | Scope decisions for each relevant area |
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
