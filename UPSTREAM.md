# Upstream manifest — what came from `baseline-starter`

| Field | Value |
| ----- | ----- |
| Status | Living (kit-only, never copied into docs repos) |
| Upstream | `baseline-starter` (sibling repo) |
| Purpose | Record every piece of this kit that came from `baseline-starter`: where from, at which commit, and how it was used. Lets the drift report flag upstream changes so they're pulled in on purpose ([`CONVERSION-TRACKER.md`](CONVERSION-TRACKER.md) §6.5). |

## How to use this

- **Add a row when a file lands** that was copied or adapted from the starter, in the same change.
- **`Source commit`** is the full starter commit the file was taken at, or last reconciled against.
- **`Use`** is one of: `reused` (near-verbatim), `adapted` (same skeleton, reworded), `rewritten` (same job, new content, structure borrowed), `rubric` (a starter standard turned into an assessment rubric).
- **Pulling an upstream change:** run the drift report, `python3 scripts/check-upstream.py --starter <path to a baseline-starter checkout>`, port what applies, then bump `Source commit` on that row. If a change doesn't apply, record it under **Declined upstream changes** so it stops being reported.
- Files written from scratch for this kit (no starter source) are not listed.

## Manifest

| Kit path | Source (`baseline-starter` path) | Source commit | Use | Notes |
| -------- | -------------------------------- | ------------- | --- | ----- |
| `README.md` | `README.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | Structure kept (how to use, core idea, layout tree, copy vs. fill-in). |
| `CLAUDE.md` | `CLAUDE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | Same sections; documentation rules replace build rules. |
| `CONTRIBUTING.md` | `CONTRIBUTING.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | |
| `ORIGIN.md` | `ORIGIN.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Starter's lessons kept; new failure modes marked as anticipated. |
| `docs/README.md` | `docs/README.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Numbering idea, folder table and front-page hand-over kept; reading paths added. |
| `KICKOFF-PROMPT.md` | `KICKOFF-PROMPT.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | Same two prompts (start, resume) and "what good looks like"; recon replaces discovery. |
| `templates/RECON-GUIDE.md` | `templates/DISCOVERY-GUIDE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | Structure kept (how to run it, principles, ladder, exit criteria, what it feeds, anti-patterns); surveys code instead of interviewing about an idea. |
| `templates/INVENTORY-TEMPLATE.md` | `docs/01_INTAKE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | Same job (the first fill-in); records what exists instead of what's planned, plus the coverage map. |
| `templates/OWNER-INTERVIEW-GUIDE.md` | `templates/DISCOVERY-GUIDE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | The interview half of discovery: question ladder, challenge-don't-transcribe, anti-patterns. |
| `templates/DOC-PLAN-TEMPLATE.md` | `templates/ROADMAP-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Living-plan rules, status vocabulary and id-scheme rules kept; items are recon / areas / assessments / refreshes instead of slices. |
| `templates/DOC-PLAN-HISTORY-TEMPLATE.md` | `templates/ROADMAP-HISTORY-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Done ledger gains a documented-commit column. |
| `templates/STATUS-REPORT-TEMPLATE.md` | `templates/STATUS-REPORT-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Same spine (DoD table, carries, merge artifacts, kickoff prompt); test totals → coverage delta; adds owner input and candidate findings. |
| `templates/PROBE-REPORT-TEMPLATE.md` | `templates/SPIKE-REPORT-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | One question, confirmed / invalidated / surprises kept; adds a safety checklist and "what the docs now say". |
| `templates/README-TEMPLATE.md` | `templates/README-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | Living front page and no-frontmatter rule kept; content is coverage, freshness, health and reading paths. |
| `docs/KIT_FEEDBACK.md` | `docs/KIT_FEEDBACK.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Same log and kit-pass notes; adds the anticipated-failure-modes table and an `upstream` tag. |
| `templates/ARCHITECTURE-TEMPLATE.md` | `docs/ARCHITECTURE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | The starter's layer vocabulary used to describe a system as built, instead of prescribing boundaries. |
| `templates/DOMAIN-MODEL-TEMPLATE.md` | `templates/DOMAIN-MODEL-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Adds name-in-code to the glossary and enforced-where to every invariant and transition. |
| `templates/DATA-MODEL-TEMPLATE.md` | `templates/DATA-MODEL-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Per component; adds source of truth and observed drift, sensitive fields. |
| `templates/INTERFACES-TEMPLATE.md` | `templates/API-CONTRACT-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Per component; as implemented, with documented vs. actual per operation and what the component consumes. |
| `templates/DEPLOY-CONTRACT-TEMPLATE.md` | `templates/DEPLOY-CONTRACT-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Per component; records the deployment as it is, with an exercised? column for operations; identity questions kept. |
| `templates/OPERATIONS-TEMPLATE.md` | `templates/NFR-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | Targets → current state with evidence; adds what lives outside the repos. |
| `templates/PRODUCT-OVERVIEW-TEMPLATE.md` | `templates/PRD-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | Plain-language what and who; non-goals and direction only when owner-confirmed. |
| `templates/CAPABILITY-TEMPLATE.md` | `templates/FEATURE-SPEC-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | User stories and acceptance criteria → observed behaviour table with evidence and test pinning. |
| `templates/SCREEN-INVENTORY-TEMPLATE.md` | `templates/UX-SPEC-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Screens × states matrix kept, recording handled / not handled / not checked as observed. |
| `docs/adr/ADR-0000-record-decisions.md` | `docs/adr/ADR-0000-record-architecture-decisions.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | Recovered decisions and accepted deviations replace forward-looking decisions. |
| `docs/adr/ADR-TEMPLATE.md` | `docs/adr/ADR-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Adds kind, evidence and confirmed-by; rationale must be confirmed, sourced or labelled inferred. |
| `docs/adr/README.md` | `docs/adr/README.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Split into recovered decisions and accepted deviations; reserved stack slots dropped. |
| `docs/rubrics/architecture.md` | `docs/ARCHITECTURE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rubric | Each rule turned into a scored item with a stable id. |
| `docs/rubrics/engineering.md` | `docs/ENGINEERING_STANDARDS.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rubric | Each rule turned into a scored item with a stable id. |
| `docs/rubrics/testing.md` | `docs/TESTING_STRATEGY.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rubric | Each rule turned into a scored item with a stable id. |
| `docs/rubrics/security.md` | `docs/SECURITY.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rubric | Each rule turned into a scored item with a stable id. |
| `docs/rubrics/deployment.md` | `docs/DEPLOYMENT.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rubric | Each rule turned into a scored item with a stable id. |
| `docs/rubrics/security.md` (SEC-06) | `docs/DEPLOYMENT.md` §2 | `8b598d59ef678411d4782657017a4678cd18b971` | rubric | Build-context rule scored under security. |
| `docs/rubrics/deployment.md` (DEP-04 … DEP-13) | `templates/NFR-TEMPLATE.md` §7, `templates/DEPLOY-CONTRACT-TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rubric | Operational-readiness and deploy-contract items. |
| `scripts/check-docs.py` | `scripts/check-docs.py` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | CONFIG for this kit's types, prefixes and template destinations; repos/ skipped; exact project-only list (B2); kit-only link rule; relative code links fail everywhere; links outside the repo fail; README-tree comments ignored (B1); pinned code links verified offline against `repos/` clones (CODE_HOSTS, CLONES_DIR); freshness report; label-format check and sourcing report. |
| `scripts/test-check-docs.py` | `scripts/test-check-docs.py` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | All starter cases kept (the dated-record case inverted to match this kit's policy); 12 cases added in 5a and 30 in 5b (code links and freshness against real throwaway git repos; label format; sourcing report), each seen failing first. |
| `LICENSE` | `LICENSE` | `8b598d59ef678411d4782657017a4678cd18b971` | reused | Identical. |
| `.editorconfig` | `.editorconfig` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Adds a 4-space rule for Python (B3). |
| `.gitignore` | `.gitignore` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | Leads with /repos/ (the clones) and /private/ (working notes with real data); stack sections dropped. |
| `.github/workflows/gate.yml` | `.github/workflows/gate.yml` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Docs job kept (self-test then gate); fetch-repos step added; stack job dropped; read-only permissions. |
| `.github/PULL_REQUEST_TEMPLATE.md` | `.github/PULL_REQUEST_TEMPLATE.md` | `8b598d59ef678411d4782657017a4678cd18b971` | rewritten | Honesty rules and structure kept; checklist is the documentation Definition of Done plus assessment-only checks. |
| `docs/00_WAYS_OF_WORKING.md` | `docs/00_WAYS_OF_WORKING.md` | `8b598d59ef678411d4782657017a4678cd18b971` | adapted | Kept: status ladder idea, frontmatter + id rules, link policy, rename rules, working with the agent, anti-patterns, right-sizing. Rewritten: lifecycle, spikes → probes, slices → areas, sequencing. |

## Declined upstream changes

Upstream changes reviewed and deliberately not ported, so the drift report stops raising them.

| Source path | Starter commit | Why declined |
| ----------- | -------------- | ------------ |
| — | — | — |
