# Baseline Documentation Kit

A kit for **documenting existing software**. Point it at one or more existing repositories and it produces a separate docs repo that **describes** the system (what it is, how it's built, how to run and operate it) and **assesses** it against the DrewskiLabs baseline standards. Every claim is traced back to the code it came from.

> **Status: under construction.** Every doc, template and script exists. The docs gate passes on the kit (`python3 scripts/check-docs.py`; self-tests `python3 scripts/test-check-docs.py` and, kit-only, `python3 scripts/test-check-upstream.py`). What's still to come is listed under the layout below. Nothing has been tested on a real system yet. Progress, decisions and open questions are tracked in [`CONVERSION-TRACKER.md`](CONVERSION-TRACKER.md).

It's the sibling of `baseline-starter`, which starts *new* projects. This kit reuses the starter's process, templates and docs gate where they fit. The input is code that already exists, not an idea.

## How to use it (planned)

1. Create a new, empty docs repo and copy this kit into it, leaving out the kit-only files (see "What's a copy vs. a fill-in").
2. Rename this file to `KIT-README.md` and write the docs repo's own `README.md` from the template.
3. Clone the repos to document into `repos/<org>/<repo>/` (gitignored).
4. Start an agent session with the kickoff prompt. It surveys the repos first (the recon guide), records what it found and what it read in the inventory, and only then writes docs.
5. Document **one area per session**, verified against the code, with every claim citing its source. Stop for review after each area.
6. Run the owner interview for what the code can't tell you (intent, history, what's deliberate).
7. Assess the system against the rubrics and hand the findings to its owners.
8. Keep the docs current with the freshness check, which flags docs whose cited code has changed.

## The core idea (one line)

**The code is the reality; cite it. Inferred ≠ observed ≠ confirmed. Document one area end to end; say what you didn't read. Never invent the "why". Never copy a secret.**

## Layout

What exists today. The docs gate checks that this block matches the files in the repo.

```
baseline-documentation/
├─ README.md                      # this file (becomes KIT-README.md in a docs repo)
├─ CLAUDE.md                      # agent operating guide
├─ KICKOFF-PROMPT.md              # "document this system" + "resume" prompts
├─ CONTRIBUTING.md                # front door for contributors (human + agent)
├─ ORIGIN.md                      # why this kit exists: the lessons it encodes
├─ LICENSE  .gitignore  .editorconfig
├─ CONVERSION-TRACKER.md          # kit-only: the conversion from baseline-starter
├─ UPSTREAM.md                    # kit-only: what came from baseline-starter, at which commit
├─ .github/
│  ├─ PULL_REQUEST_TEMPLATE.md    # the documentation Definition of Done as a PR checklist
│  └─ workflows/
│     └─ gate.yml                 # CI: self-test → fetch-repos → docs gate
├─ scripts/
│  ├─ check-docs.py               # THE DOCS GATE (stdlib Python)
│  ├─ test-check-docs.py          # its self-test (also covers fetch-repos)
│  ├─ fetch-repos.py              # clones / fetches every repo the docs cite, into repos/
│  ├─ check-upstream.py           # kit-only: drift report against baseline-starter
│  └─ test-check-upstream.py      # kit-only: its self-test
├─ docs/
│  ├─ README.md                   # docs map + one reading path per reader
│  ├─ 00_WAYS_OF_WORKING.md       # the documentation spine
│  ├─ KIT_FEEDBACK.md             # feedback to the kit (carry stub, append)
│  ├─ adr/
│  │  ├─ README.md               # index: recovered decisions + accepted deviations
│  │  ├─ ADR-0000-record-decisions.md  # how ADRs work in a docs repo
│  │  └─ ADR-TEMPLATE.md
│  └─ rubrics/                    # assessment rubrics derived from baseline-starter's standards
│     ├─ README.md               # index + scoring rules
│     ├─ architecture.md  engineering.md  testing.md
│     └─ security.md  deployment.md
└─ templates/
   ├─ RECON-GUIDE.md              # how the agent surveys a repo (read, not filled)
   ├─ OWNER-INTERVIEW-GUIDE.md    # what to ask owners (read, not filled)
   ├─ DIAGRAM-GUIDE.md            # Mermaid-first diagrams + evidence tables (read, not filled)
   ├─ README-TEMPLATE.md          # the docs repo's front page
   ├─ SYSTEM-MAP-TEMPLATE.md      # → docs/01_SYSTEM_MAP.md
   ├─ INVENTORY-TEMPLATE.md       # → docs/02_INVENTORY.md (with coverage map)
   ├─ DOC-PLAN-TEMPLATE.md        # → docs/03_DOC_PLAN.md
   ├─ DOC-PLAN-HISTORY-TEMPLATE.md
   ├─ PRODUCT-OVERVIEW-TEMPLATE.md
   ├─ ARCHITECTURE-TEMPLATE.md    # as-built architecture
   ├─ DOMAIN-MODEL-TEMPLATE.md
   ├─ OPERATIONS-TEMPLATE.md
   ├─ GETTING-STARTED-TEMPLATE.md # per component
   ├─ DATA-MODEL-TEMPLATE.md      # per component
   ├─ INTERFACES-TEMPLATE.md      # per component
   ├─ DEPLOY-CONTRACT-TEMPLATE.md # per component
   ├─ CAPABILITY-TEMPLATE.md
   ├─ SCREEN-INVENTORY-TEMPLATE.md
   ├─ PROBE-REPORT-TEMPLATE.md
   ├─ ASSESSMENT-TEMPLATE.md
   └─ STATUS-REPORT-TEMPLATE.md
```

**Still to come:** a worked example in `examples/` (Phase 6).

The layout of a docs repo built with the kit, and the reading paths for each kind of reader, are in the docs map: [`docs/README.md`](docs/README.md).

## What's a copy vs. a fill-in (planned)

- **Carry as-is:** `CLAUDE.md`, `CONTRIBUTING.md`, `ORIGIN.md`, `KICKOFF-PROMPT.md`, `LICENSE`, `.gitignore`, `.editorconfig`, `.github/`, `scripts/check-docs.py` + self-test, `scripts/fetch-repos.py`, `docs/00_WAYS_OF_WORKING.md`, `docs/adr/` meta docs, `docs/rubrics/`, and the whole `templates/` folder (the three guides are read in place; the templates are what new docs are copied from). The gate's CONFIG block is filled in with the repos being documented.
- **Fill in per docs repo** (from `templates/`): the system map, inventory, documentation plan + history, product overview, architecture, domain model, operations, the per-component docs, capabilities, screen inventories, recovered ADRs, probes, assessments and status reports.
- **Renamed, then replaced:** this file, as `KIT-README.md`, with the docs repo's own `README.md` written from the template.
- **Carry the stub, then append:** `docs/KIT_FEEDBACK.md`.
- **Kit-only, never copied:** `CONVERSION-TRACKER.md`, `UPSTREAM.md`, `scripts/check-upstream.py`, `scripts/test-check-upstream.py`.

## Origin

This kit is forked from `baseline-starter` and carries its lessons: reality before paper, decided ≠ validated, coverage honesty and secure from day zero. It adds the failure modes specific to documenting code that already exists ([`ORIGIN.md`](ORIGIN.md)). What came from the starter, and at which commit, is listed in [`UPSTREAM.md`](UPSTREAM.md).

## License

[MIT](LICENSE) © DrewskiLabs, carried from `baseline-starter`.
