<!--
DOCS REPO README TEMPLATE — copy to the docs repo's root as README.md in its first session, AFTER renaming the kit's own README.md to KIT-README.md (see docs/README.md, "The repo front page"). The front page every reader lands on: what system this documents, how much is covered, how fresh it is, how healthy it looked at the last assessment, and where each reader starts.

No YAML frontmatter here: a frontmatter block renders as junk on a repo's front page.

Keep it LIVING: coverage, freshness and status rot fastest, so update them in the same change as each status report. Delete sections that don't apply yet rather than leaving placeholders on the front page.

LINK ONLY WHAT EXISTS. The reading paths below link docs (architecture, domain model, product overview, operations, assessments) that a new docs repo won't have for a while, and the gate fails a link to a missing file. In the first session, replace each such link with the doc's name in code style plus "(not yet written: <item id>)", and turn it back into a link in the same change that writes the doc. Do the same in docs/README.md's reading paths.
-->

# <System> documentation

<One or two sentences: what the system is and who relies on it, in plain language. Label intent "(inferred)" until an owner confirms it.>

This repo **documents and assesses** <System>, whose code lives in <N> other repos ([system map](docs/01_SYSTEM_MAP.md)). It contains no application code.

> Built with the DrewskiLabs baseline documentation kit (see [`KIT-README.md`](KIT-README.md)). Every claim about behaviour links to the exact commit it was checked against.

## Start here

| If you are… | Start with |
| ----------- | ---------- |
| **An engineer joining** | <link to the main component's getting-started> → [architecture](docs/05_ARCHITECTURE.md) → [domain model](docs/06_DOMAIN_MODEL.md) |
| **An AI agent** | [`CLAUDE.md`](CLAUDE.md) → the newest [status report](docs/status-reports/) → [documentation plan](docs/03_DOC_PLAN.md) |
| **A stakeholder** | [product overview](docs/04_PRODUCT_OVERVIEW.md) → <link to the newest assessment's summary> |
| **An operator** | <link to each component's deploy contract> → [operations](docs/07_OPERATIONS.md) |

The full reading paths are in the [docs map](docs/README.md).

## Coverage and freshness

As of <YYYY-MM-DD>. The freshness check is the source of truth; this table is its summary.

| Component or area | Docs status | Documented at | Fresh? |
| ----------------- | ----------- | ------------- | ------ |
| <name, linked> | <Draft · Verified · Confirmed> | <repo @ short hash> | ✅ current · ⚠ stale since <date> |

**Not documented yet:** <list; say so plainly>. **Out of scope:** <list>.

## Health

<The headline of the newest assessment in one or two plain sentences, with its date and the commits it scored, linked. Or: "No assessment yet." Keep detail and findings in the report itself.>

## Status

- **Phase:** <recon · documenting · assessing · maintaining>.
- **Resume from:** the newest status report, <link>.
- **Next:** <the next plan item>. See the [documentation plan](docs/03_DOC_PLAN.md).

## How this repo works

- Agent guide: [`CLAUDE.md`](CLAUDE.md). Process spine: [`docs/00_WAYS_OF_WORKING.md`](docs/00_WAYS_OF_WORKING.md). Docs map: [`docs/README.md`](docs/README.md).
- The code repos are cloned under `repos/` (gitignored) and are only ever read.
- **Docs gate:** `python3 scripts/check-docs.py` (self-test: `python3 scripts/test-check-docs.py`). It checks that doc links resolve and that code links are pinned and exist at their commits in the clones, and prints a freshness report. It needs the clones under `repos/` to be present and fetched.

## Access

<Who can read this repo, and why. It should be no more widely readable than the code it describes, and assessments may be restricted further (docs/00_WAYS_OF_WORKING.md §8).>
