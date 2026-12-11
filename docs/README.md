---
id:     DOC-DOCS-MAP
type:   index
status: Living
---
# Documentation map

| Field   | Value |
| ------- | ----- |
| Status  | Living |
| Reader  | Everyone: start here to find your reading path |
| Purpose | The layout of a docs repo built with this kit, the numbering scheme, and one reading path per reader. Statuses and conventions are defined in [`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md). |

## Reading paths

Each fact lives in exactly one doc. Each kind of reader gets an ordered path through those docs instead of a separate copy. Follow yours; skip any doc the system doesn't have (a library has no deploy contract).

| Reader | Needs | Read in this order |
| ------ | ----- | ------------------ |
| **Engineer joining** | What it is, how to run it, where things live, why it's shaped this way | `01_SYSTEM_MAP` → the component's `getting-started` → `05_ARCHITECTURE` → `06_DOMAIN_MODEL` → the component's `data-model` and `interfaces` → `capabilities/` for the area you're working on → `adr/` |
| **AI agent** | The same as an engineer, plus how sure each claim is and where to resume | [`CLAUDE.md`](../CLAUDE.md) (repo root) → the newest `status-reports/` entry → `03_DOC_PLAN` → `01_SYSTEM_MAP` → the docs for the area in hand. Confidence labels and citations are defined in [`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md) §4. |
| **Stakeholder** | What it does, for whom, how healthy it is, what needs attention | `04_PRODUCT_OVERVIEW` → the summary at the top of the newest `assessments/` report → `01_SYSTEM_MAP` for who owns what |
| **Operator** | How to deploy, configure, monitor, back up and restore it, without the source | `01_SYSTEM_MAP` → each component's `deploy-contract` → `07_OPERATIONS` |

> In a docs repo, replace each generic name above with a link **as its doc is written**, not all at once: most of these docs appear late (the system-level docs come after the areas they summarise). Until then, keep the name in code style, marked "(not yet written: <item id>)". The repo's front page (`README.md`) repeats these paths as links, so update both in the same change.

## The numbering scheme

- **`00`** is the process spine, carried as-is from the kit.
- **`01`–`07`** are the **system-level** docs: one each per docs repo, written roughly in this order as documentation proceeds.
- **`components/<name>/`** holds the **per-component** docs: one folder per deployable or library. A component is usually one repo; a monorepo may hold several. A single-repo system still has one component folder, so every docs repo has the same shape.
- **Other folders** hold the many-per-system artifacts.

The numbers are reserved slots: don't reuse or renumber them. Create a file when its stage arrives.

## System-level docs (00–07)

| # | Doc | What it is | Carry vs. fill in | Template |
| - | --- | ---------- | ----------------- | -------- |
| 00 | [`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md) | The process spine: lifecycle, confidence and citations, freshness, coverage, probes, assessing, working with the agent. | Carry as-is | — |
| 01 | `01_SYSTEM_MAP.md` | Repos and components covered, owners, the commit each was documented at, how the components connect. **First stop for every reader.** | Fill in | [`SYSTEM-MAP-TEMPLATE.md`](../templates/SYSTEM-MAP-TEMPLATE.md) |
| 02 | `02_INVENTORY.md` | The recon output: what each repo contains, observed stack, entry points, existing docs and how trustworthy they look, and the **coverage map**. One section per repo. | Fill in | [`INVENTORY-TEMPLATE.md`](../templates/INVENTORY-TEMPLATE.md) (guided by [`RECON-GUIDE.md`](../templates/RECON-GUIDE.md)) |
| 03 | `03_DOC_PLAN.md` (+ `03_DOC_PLAN-HISTORY.md`) | The ordered plan of areas to document, and its append-only history of re-sequencing and completed areas. | Fill in | [`DOC-PLAN-TEMPLATE.md`](../templates/DOC-PLAN-TEMPLATE.md) + [`DOC-PLAN-HISTORY-TEMPLATE.md`](../templates/DOC-PLAN-HISTORY-TEMPLATE.md) |
| 04 | `04_PRODUCT_OVERVIEW.md` | What the system is for and who uses it, in plain language. Mostly *inferred* until an owner confirms. | Fill in | [`PRODUCT-OVERVIEW-TEMPLATE.md`](../templates/PRODUCT-OVERVIEW-TEMPLATE.md) |
| 05 | `05_ARCHITECTURE.md` | The as-built architecture across components: layers, boundaries, dependency direction, where I/O happens. | Fill in | [`ARCHITECTURE-TEMPLATE.md`](../templates/ARCHITECTURE-TEMPLATE.md) |
| 06 | `06_DOMAIN_MODEL.md` | The shared language, entities, relationships and invariants, and **where each invariant is enforced** (or that it isn't). | Fill in | [`DOMAIN-MODEL-TEMPLATE.md`](../templates/DOMAIN-MODEL-TEMPLATE.md) |
| 07 | `07_OPERATIONS.md` | What's measured, alerted on, backed up and restorable **today**, with evidence and gaps. | Fill in | [`OPERATIONS-TEMPLATE.md`](../templates/OPERATIONS-TEMPLATE.md) |

## Per-component docs (`components/<name>/`)

| Doc | When | Template |
| --- | ---- | -------- |
| `getting-started.md` | Always. Setup, run and test commands, **verified by running them**. | [`GETTING-STARTED-TEMPLATE.md`](../templates/GETTING-STARTED-TEMPLATE.md) |
| `data-model.md` | The component owns a datastore. Source of truth (migrations, ORM or live schema) and any drift between them. | [`DATA-MODEL-TEMPLATE.md`](../templates/DATA-MODEL-TEMPLATE.md) |
| `interfaces.md` | The component exposes an API, events, a CLI or a library surface. Documented vs. actual behaviour per operation. | [`INTERFACES-TEMPLATE.md`](../templates/INTERFACES-TEMPLATE.md) |
| `deploy-contract.md` | The component is deployed. Written for an operator who doesn't have the source. | [`DEPLOY-CONTRACT-TEMPLATE.md`](../templates/DEPLOY-CONTRACT-TEMPLATE.md) |

## Folders

| Folder | Holds | Template |
| ------ | ----- | -------- |
| `capabilities/` | One doc per capability, which may span components: what it does today, where it lives, how it's tested. | [`CAPABILITY-TEMPLATE.md`](../templates/CAPABILITY-TEMPLATE.md) |
| `ux/` | One screen/flow inventory per UI: every screen and the states it handles (empty, loading, error, success, permission-limited). | [`SCREEN-INVENTORY-TEMPLATE.md`](../templates/SCREEN-INVENTORY-TEMPLATE.md) |
| `adr/` | Recovered decisions (rationale *inferred* until confirmed) and accepted deviations from assessments. Append-only: supersede, don't edit. | [`adr/ADR-TEMPLATE.md`](adr/ADR-TEMPLATE.md) |
| `probes/` | One report per probe: a time-boxed check against the running system. | [`PROBE-REPORT-TEMPLATE.md`](../templates/PROBE-REPORT-TEMPLATE.md) |
| `assessments/` | Frozen assessment reports, one per assessment, each scored against the rubrics at stated commits. | [`ASSESSMENT-TEMPLATE.md`](../templates/ASSESSMENT-TEMPLATE.md) |
| [`rubrics/`](rubrics/README.md) | The five assessment rubrics (architecture, engineering, testing, security, deployment), derived from `baseline-starter`. Carried as-is. | — |
| `diagrams/` | Excalidraw diagrams only (`.excalidraw.svg`, scene embedded), for pictures Mermaid can't lay out. Mermaid diagrams live inline in their docs. Created when the first one is drawn. | [`DIAGRAM-GUIDE.md`](../templates/DIAGRAM-GUIDE.md) |
| `status-reports/` | Session handoffs: one per documented area or other block of work. Start from the newest. | [`STATUS-REPORT-TEMPLATE.md`](../templates/STATUS-REPORT-TEMPLATE.md) |

Templates are carried into the docs repo's own `templates/` folder, so new docs start from them and their links resolve.

## Docs repo layout (once underway)

```
<system>-docs/
├─ README.md                  # front page: coverage, freshness, health, reading paths
├─ KIT-README.md              # the kit's README, renamed on day one (see below)
├─ CLAUDE.md                  # agent guide: the agent reader's entry point
├─ CONTRIBUTING.md  ORIGIN.md  LICENSE  .gitignore  .editorconfig
├─ .github/                   # PR template (documentation DoD) + docs gate CI
├─ scripts/                   # docs gate + its self-test
├─ templates/                 # carried from the kit: guides + templates new docs start from
├─ repos/                     # GITIGNORED local clones: repos/<org>/<repo>
└─ docs/
   ├─ README.md               # this map
   ├─ 00_WAYS_OF_WORKING.md   # documentation spine                (carry)
   ├─ 01_SYSTEM_MAP.md        # repos, components, owners, documented commits, connections
   ├─ 02_INVENTORY.md         # recon output + coverage map, one section per repo
   ├─ 03_DOC_PLAN.md          # documentation plan                 (living)
   ├─ 03_DOC_PLAN-HISTORY.md  # re-sequencing + done log           (append-only)
   ├─ 04_PRODUCT_OVERVIEW.md  # what it's for, who uses it
   ├─ 05_ARCHITECTURE.md      # as-built architecture, system level
   ├─ 06_DOMAIN_MODEL.md      # shared language, entities, invariants
   ├─ 07_OPERATIONS.md        # what's measured, alerted, backed up today
   ├─ KIT_FEEDBACK.md         # feedback to the kit                (carry stub, append)
   ├─ components/<name>/      # getting-started · data-model · interfaces · deploy-contract
   ├─ capabilities/
   ├─ ux/
   ├─ adr/
   ├─ probes/
   ├─ assessments/
   ├─ diagrams/               # Excalidraw .excalidraw.svg only, by exception
   ├─ rubrics/                # (carry)
   └─ status-reports/
```

## The repo front page

A fresh copy of the kit arrives with a root `README.md` describing **the kit**. In the docs repo's first session, hand the front page over to the system being documented:

1. Rename `README.md` to `KIT-README.md`. The kit's overview keeps its content and links, just not the front page.
2. Write a new `README.md` from [`README-TEMPLATE.md`](../templates/README-TEMPLATE.md): what the system is, which repos and components are covered and at which commits, freshness, the latest assessment's headline, the reading paths, and where to resume.

From then on the front page is **living**: update its coverage, freshness and status lines in the same change as each status report.
