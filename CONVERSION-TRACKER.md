# Baseline Documentation Kit — Conversion Tracker

| Field | Value |
| ----- | ----- |
| Status | Draft (living) |
| Started | 2026-12-10 |
| Source kit | `baseline-starter` (sibling repo) @ `8b598d5` (2026-08-05) |
| Purpose | Track the conversion of the greenfield **baseline starter kit** into a **documentation kit** whose input is one or more existing repositories, and the work to implement it. |

**Resume here:** Phases 0–5 are built (5c's decisions still waiting for review, §8). **Phase 6, the Budgeteer trial**, is under way in `Docs/budgeteer-docs`: recon and the owner interview are done there. **K1 is folded back into the kit** (an existing-docs strategy: adopt and link / supersede / ignore, spine §4.8), waiting for review, and the trial repo now carries the updated spine and templates. Remaining trial feedback: K2–K7. Q5 and Q8 are open. In the trial, `BGT-A01` (getting started), `BGT-A04` (sign-in and household scoping) `BGT-A05` (backup and restore) `BGT-A06` (money and allocation) `BGT-A07` (deployment), `BGT-A08` (accounts and reconciliation) `BGT-A09` (recurring and templates) and `BGT-A10` (budget tracking, after an approved split of the analysis area into A10/A12/A13/A14) `BGT-A12` (forecast and pay periods) `BGT-A13` (debts and net worth) `BGT-A14`–`BGT-A16` (the web screen inventory, complete) and `BGT-A11`/`BGT-A17` (all four system-level docs) are done: **every documentation item in the trial is complete.** The assessment is split X01/X02/X03; the three-part assessment (`BGT-X01`–`X03`) is done: **the trial's plan is complete.** The kit fold-back is under way in four groups; **All four fold-back groups are done: every trial feedback item (K1–K18) is in the kit.** **Next:** review. Since then, a diagram guide (Mermaid first, Excalidraw by exception) has been added, also waiting for review. Still open from the trial: the owner's fact-check of the three assessment reports (the security one is now marked `access: owner-only`). The owner's fact-check of the three assessment reports stays open (the security one is owner-only until then).

---

## 1. The pivot in one table

| | `baseline-starter` (source) | `baseline-documentation` (target) |
| - | --------------------------- | --------------------------------- |
| Input | An idea in someone's head | One or more existing repositories (code, config, history, existing docs) plus the people who own them |
| Front door | Discovery conversation → `01_INTAKE` | Repo reconnaissance (read the code) → inventory, **then** a short owner interview for what the code can't tell you |
| "Reality" | Unknown, has to be probed with spikes | Mostly sitting in the repo, ready to read. The risk is **misreading** it or **making up the why** |
| Direction | Docs → code (spec first, then build) | Code → docs (describe what exists, with provenance) |
| Main failure the kit guards against | Polished system built on unvalidated assumptions | Polished docs that confidently describe a system that isn't the one in the repo |
| Unit of progress | Vertical slice (data → API → UI) | One documented area (a subsystem/capability end to end), verified against the code |
| Output | A project with a docs/ tree and code | A docs tree (in the repo or alongside it) that a new engineer or agent can trust |

## 2. The core ideas, translated

The spine's principles mostly carry over. The words change, the intent doesn't.

| Starter-kit principle | Documentation-kit equivalent |
| --------------------- | ---------------------------- |
| Reality before paper | **The code is the reality.** Every claim about behaviour is traced to source (path + commit) or to running it. Don't write from the README, comments or memory alone. |
| Decided ≠ validated (status ladder) | **Inferred ≠ observed ≠ confirmed.** A claim is *inferred* (read from names/comments/structure), *observed* (checked against the code, or by running tests or the app), or *confirmed* (an owner agreed it's intended, not accidental). Rationale ("why") can almost never get past *inferred* without an owner. |
| Spike first | **Probe when reading isn't enough.** Run the tests, boot the app, hit the endpoint, query the schema. Same time-box and same "confirmed / invalidated" report shape. |
| Vertical, not horizontal | **Document one area end to end** (its domain → data → interface → UI → deploy) rather than "all data models, then all APIs". Each pass leaves one area usable for a reader. |
| Front-load risk | **Start with the most misunderstood or highest-blast-radius area**: auth, money, data ownership, deploy. |
| Usable at every step | "Could a new engineer act on this doc today?" after every area. |
| Secure from commit zero | **Docs never quote secrets, real data or PII** found in the repo (`.env`, fixtures, dumps, logs). Name where they live; don't copy their contents. |
| Summary Drift / Unasked-Question Gate | **Coverage honesty.** Track which repos/dirs/services were actually read. A docs set that covers 3 of 10 services has to say so. |

## 3. Source inventory and disposition

**Disposition key**
- **Reuse:** carry over nearly unchanged.
- **Adapt:** same skeleton, reworded for describing existing code instead of planning new code.
- **Rewrite:** same job, new content.
- **Lens:** keep, but turn it from rules imposed on the project into a **rubric for assessing** the existing repo (assessment is in scope per Q2, see §6.2).
- **Drop:** not needed.
- **Defer:** decide later.

### 3.1 Root files

| Source | Disposition | Role in the documentation kit | Notes |
| ------ | ----------- | ----------------------------- | ----- |
| `README.md` | Rewrite | The kit's front page | The structure (how to use, layout tree, copy vs. fill-in) is a good model to keep. |
| `CLAUDE.md` | Rewrite | Agent operating guide for documenting a repo | New non-negotiables: cite provenance, never invent rationale, never copy secrets, record coverage, stop for owner confirmation. Keep "stop and flag conflicts" and "one area per session, then stop". |
| `KICKOFF-PROMPT.md` | Rewrite | "Document this repo" and "Resume documentation" prompts | The format carries over exactly. Needs inputs for repo path(s)/URLs, commit SHA, and audience. |
| `ORIGIN.md` | Adapt | Why this kit exists | Keep the starter's lessons as background, and add the doc-from-code failure modes from §5. |
| `CONTRIBUTING.md` | Adapt | Short front door | Small. |
| `LICENSE`, `.editorconfig` | Reuse | — | |
| `.gitignore` | Adapt | Keeps working notes, raw repo dumps and probe output out of the docs repo | The ETL two-grade split (SECURITY §1) applies directly: raw extraction stays local, redacted findings get committed. |
| `.env.example` | Defer | Maybe repo/API tokens for reading private remotes | Only if the kit grows tooling that clones or calls APIs. |

### 3.2 `docs/` (process and reference)

| Source | Disposition | Role in the documentation kit | Notes |
| ------ | ----------- | ----------------------------- | ----- |
| `00_WAYS_OF_WORKING.md` | Adapt (heavy) | The process spine | Keep: §4 status ladder + frontmatter + link policy (re-labelled, see §2), §9 working-with-agent (status reports, one block per session, kit feedback), §10 anti-patterns (plus new ones), §11 right-sizing. Rewrite: §3 lifecycle → *Recon → Draft → Verify → Confirm*; §5 vertical slices → documented areas; §6 spikes → probes; §7 sequencing → area ordering. |
| `README.md` (doc map) | Adapt | Map of the output docs tree | The numbering scheme idea carries; the numbered slots change (see §4.3). |
| `01_INTAKE.md` | Rewrite | → **Repo inventory** record | See §4.1. |
| `ARCHITECTURE.md` | Lens + template source | Layer/boundary model for *describing* a repo, and assessing it | Its layers (presentation / application / domain / adapters) are a solid vocabulary for an "as-built architecture" doc. |
| `ENGINEERING_STANDARDS.md` | Lens | Assessment rubric | The DoD and §4 patterns become checklist items: "does the repo do X? evidence?" |
| `TESTING_STRATEGY.md` | Lens | Assessment rubric + "how this repo is tested" doc | The **coverage-audit method** in §3 (enumerate files vs. what the step actually read) is directly reusable for documentation coverage. |
| `SECURITY.md` | Lens + rules | Rubric, plus the kit's own handling rules for secrets found in repos | §1 (secrets, ETL two-grade split) governs how *we* handle what we read. |
| `DEPLOYMENT.md` | Lens | Rubric for deploy docs | Its "cheap now, breaking later" rules are good probing questions for an existing deploy. |
| `KIT_FEEDBACK.md` | Reuse | Same job: feedback from use back to this kit | Also a good place to log things that should go back to `baseline-starter`. |
| `adr/ADR-0000-…` | Adapt | How ADRs work in documented repos | Add **recovered decisions**: ADRs written after the fact, status capped at `Inferred` until an owner confirms. |
| `adr/ADR-TEMPLATE.md` | Adapt | Same, plus provenance fields | Add `Evidence` (commits/PRs/files) and a rule that rationale needs an owner or a written source. |
| `adr/README.md` | Reuse | ADR index | Drop the reserved 0001/0002 stack slots; the stack is *observed*, not decided. |

### 3.3 `templates/`

| Source | Disposition | Role in the documentation kit | Notes |
| ------ | ----------- | ----------------------------- | ----- |
| `DISCOVERY-GUIDE.md` | Rewrite | → **Recon guide** + **owner-interview guide** | The structure (how to run it, principles, question ladder, exit criteria, anti-patterns) is the model. See §4.1. |
| `DOMAIN-MODEL-TEMPLATE.md` | Adapt (light) | Domain model recovered from code | Already storage-neutral. Add provenance per entity and an "invariants enforced where?" column (code path, or "not enforced"). |
| `DATA-MODEL-TEMPLATE.md` | Adapt (light) | Physical schema from migrations/ORM/DB | Add "source of truth" (migrations vs. ORM vs. live DB) and "drift observed". Strong candidate for partial generation. |
| `API-CONTRACT-TEMPLATE.md` | Adapt (light) | Interface contract as implemented | Add "documented vs. actual" per operation. Could be generated from OpenAPI or a route table where one exists. |
| `NFR-TEMPLATE.md` | Adapt | Operational reality: what's measured, alerted, backed up *today* | Turn targets into "current state + evidence + gap". |
| `DEPLOY-CONTRACT-TEMPLATE.md` | Reuse (mostly) | Already describes a real deployment | Maybe the best fit of all the templates: it's written for an operator who doesn't have the source. |
| `README-TEMPLATE.md` | Adapt | Front page for the documented repo (or system) | Status section → documentation coverage + freshness (commit documented against). |
| `FEATURE-SPEC-TEMPLATE.md` | Adapt | → **Capability doc**: what a feature does today, where it lives, how it's tested | Acceptance criteria → observed behaviour plus the tests that pin it. Drop user stories, or mark them inferred. |
| `UX-SPEC-TEMPLATE.md` | Adapt | → **Screen/flow inventory** for apps with a UI | The screens × states matrix is very useful for finding gaps (e.g. no empty state handled). |
| `PRD-TEMPLATE.md` | Adapt (heavy) | → **Product overview**: what it's for, who uses it | Almost everything is *inferred* until an owner confirms. Value hypothesis/success metrics: drop or move to owner interview. |
| `SPIKE-REPORT-TEMPLATE.md` | Adapt | → **Probe report** | "Name the concrete reality source and confirm it holds the reality you need" is exactly right for probes. |
| `STATUS-REPORT-TEMPLATE.md` | Adapt | Session handoff | Keep the shape and the kickoff prompt. The DoD table becomes the documentation DoD (§4.4). Test totals → coverage totals. |
| `ROADMAP-TEMPLATE.md` + `ROADMAP-HISTORY-TEMPLATE.md` | Adapt | → **Documentation plan**: ordered areas to document, plus history | The id scheme, Living/Append-only split and status vocabulary all carry. |
| `SCHEMA-MAP-TEMPLATE.md` | Defer | Possibly a "generated, don't hand-edit" reference | Its "generated from the real docs, regenerate, never hand-drift" stance is the model for any generated docs. |

### 3.4 Tooling, CI, examples

| Source | Disposition | Role in the documentation kit | Notes |
| ------ | ----------- | ----------------------------- | ----- |
| `scripts/check-docs.py` | Reuse + extend | Docs gate | Strong fit: its **doc → code strict** policy is exactly what a doc-from-code kit needs. Extensions: resolve code links **into the target repo(s)** (web links pinned to a commit, checked against local clones, per Q9); new frontmatter types and prefixes; a provenance check (claims cite a source); multi-repo link syntax. Only the CONFIG block is meant to change per project. Anything beyond that is a fork of the script, which Q6 accepts: it's forked and tracked by the drift report (§6.5). |
| `scripts/test-check-docs.py` | Reuse + extend | Self-test | Every new check comes with a test that has been seen to fail. |
| `.github/workflows/gate.yml` | Adapt | CI for the docs repo | Keep the `docs` job. The `stack` job is irrelevant unless the docs live inside the target repo. Add an optional **freshness check**: has the documented code changed since the SHA the docs cite? |
| `.github/PULL_REQUEST_TEMPLATE.md` | Rewrite | PR checklist = documentation DoD | Same honesty rules (n/a with a reason, never tick to look complete). |
| `examples/taskjot/` | Drop → replace | A worked example of documenting a **real, small, public** repo | We need an example where the input is code. Picking the repo is Q7. |
| `.claude/settings.local.json` | Drop | — | Local to that checkout. |

## 4. New materials the pivot needs

Things `baseline-starter` doesn't have an equivalent for.

### 4.1 Front door

- [x] **Recon guide** ([`templates/RECON-GUIDE.md`](templates/RECON-GUIDE.md), replaces DISCOVERY-GUIDE): how the agent surveys a repo before writing anything. Covers entry points, build/run/test commands, dependency manifests, schema/migrations, routes, config and env, CI/deploy, existing docs, git history (hot files, ownership, age), and **what not to read or copy** (secrets, data).
- [x] **Repo inventory record** ([`templates/INVENTORY-TEMPLATE.md`](templates/INVENTORY-TEMPLATE.md), replaces `01_INTAKE`): what the repo(s) contain, the observed stack, entry points, the existing docs and how trustworthy they look, the **riskiest misunderstandings**, the first areas to document, and the **coverage map** (what was read, what wasn't).
- [x] **Owner-interview guide** ([`templates/OWNER-INTERVIEW-GUIDE.md`](templates/OWNER-INTERVIEW-GUIDE.md)): the short list of questions the code can't answer (intent, the "why" behind odd choices, what's deprecated, what's accidental vs. deliberate, who the users are). Run *after* recon, so the questions are specific.

### 4.2 Conventions

All four are written into the spine in Phase 2:

- [x] **Provenance convention**: [`docs/00_WAYS_OF_WORKING.md`](docs/00_WAYS_OF_WORKING.md) §4.3.
- [x] **Confidence/status ladder**: doc status (`Draft` → `Verified` → `Confirmed`) in §4.1; claim confidence (observed via citation, `(inferred)`, `(confirmed: …)`) in §4.2. `Stale` became a computed signal, not a status.
- [x] **Freshness rule**: §4.6 (compared against the default branch, limited to the files each doc cites).
- [x] **Secrets-and-data handling rule**: §8.

### 4.3 Output docs repo layout (accepted 2026-12-10)

The layout, folder purposes and reading paths now live in the docs map, [`docs/README.md`](docs/README.md), their single home. This section keeps only what matters to building the kit: where each piece comes from, and the layout decisions.

**How the pieces map back to the starter and to readers:**

| Path | Kind | From (`baseline-starter`) | Main reader |
| ---- | ---- | ------------------------- | ----------- |
| `00_WAYS_OF_WORKING` | carry | `00_WAYS_OF_WORKING` (heavy adapt) | agents, kit users |
| `01_SYSTEM_MAP` | fill in | new | everyone (first stop) |
| `02_INVENTORY` | fill in | replaces `01_INTAKE` | agents, engineers |
| `03_DOC_PLAN` (+ history) | fill in | ROADMAP (+ history) | agents, kit users |
| `04_PRODUCT_OVERVIEW` | fill in | PRD (heavy adapt) | stakeholders |
| `05_ARCHITECTURE` | fill in | new, using `ARCHITECTURE.md`'s layer vocabulary | engineers, agents |
| `06_DOMAIN_MODEL` | fill in | DOMAIN-MODEL | engineers, agents |
| `07_OPERATIONS` | fill in | NFR | operators |
| `components/<name>/getting-started` | fill in, per component | new | engineers, agents |
| `components/<name>/data-model` | fill in, per component | DATA-MODEL | engineers, agents |
| `components/<name>/interfaces` | fill in, per component | API-CONTRACT | engineers, agents |
| `components/<name>/deploy-contract` | fill in, per component | DEPLOY-CONTRACT | operators |
| `capabilities/` | many | FEATURE-SPEC (as capability doc) | engineers, stakeholders |
| `ux/` | many | UX-SPEC (as screen/flow inventory) | engineers |
| `adr/` | many | ADR template + recovered-decision rules | engineers, agents |
| `probes/` | many | SPIKE-REPORT (as probe report) | agents, engineers |
| `assessments/` | many, frozen | `reviews/` `audit` type | stakeholders (summary), owners (findings) |
| `rubrics/` | carry | ARCHITECTURE, ENGINEERING_STANDARDS, TESTING_STRATEGY, SECURITY, DEPLOYMENT | assessors |
| `status-reports/` | many | STATUS-REPORT | agents, kit users |

**Layout decisions** (accepted 2026-12-10, logged in §8):

1. **System-level docs are numbered; per-component docs live in `components/<name>/`.** A system of several repos has one shared language and architecture, but each deployable has its own data, interfaces and deploy. A single-repo system just has one component folder, so every docs repo has the same shape. A component is usually one repo; a monorepo may hold several.
2. **Clones live in a gitignored `repos/<org>/<repo>/` inside the docs repo.** The checker's repo → clone map (§6.6) then becomes a fixed rule instead of per-machine paths, and CI fills the same folder. Gitignoring it keeps code (and anything sensitive in it) out of the docs repo.
3. **`reviews/` becomes `assessments/`**, with its own frontmatter type `assessment` and id prefix `ASMT-`. "Assessment" is the word stakeholders will see. The other new types get their own prefixes too: capability `CAP-`, probe `PROBE-` (finalised in the spine, §4.4).
4. **The starter's README hand-over is kept:** the kit's `README.md` becomes `KIT-README.md` when a docs repo starts, and the front page is written from a template.
5. **The inventory is one doc with a section per repo**, split into a folder only if it outgrows that (right-sizing).
6. **Kit-only files** stay in the kit and are not copied into docs repos: this tracker, the upstream manifest (`UPSTREAM.md`, §6.5) and the drift report script.

### 4.4 Documentation Definition of Done

Moved into the spine: [`docs/00_WAYS_OF_WORKING.md`](docs/00_WAYS_OF_WORKING.md) §5.3, with two checks added (no judgements in descriptive docs; front page and docs map updated in the same change).

### 4.5 Possibly: generators

Some sections can be generated rather than written: route tables, schema tables, env-var lists, dependency lists. The starter already has the rule for this ("generated, never hand-edited" docs, and generators take their output location as an input). Whether we build any is Q5.

## 5. New anti-patterns to name

Failure modes specific to documenting existing code. They go into the adapted §10 and `ORIGIN.md`.

- **Fabricated Rationale**: writing a confident "why" for a decision nobody explained. This is the doc-from-code version of *Spec-Ahead-of-Reality*.
- **README Laundering**: repeating an existing README or comment as fact without checking it against the code.
- **Code Paraphrase**: docs that restate the code line by line, rot on every commit and add nothing. Document intent, contracts, invariants and the map, not the implementation.
- **Silent Coverage Gap**: documenting the parts that were easy to read, with nothing saying what was skipped. This is the doc-from-code version of the *Unasked-Question Gate*.
- **Snapshot Without a Timestamp**: docs with no record of which commit they describe, so a reader can't tell they're stale.
- **Bug-as-Behaviour**: documenting a defect as intended behaviour. This is the §9 "pin what you want true; file what you don't" rule applied to docs: odd behaviour becomes an open question for the owner, not a documented feature.
- **Secret Echo**: quoting config values, connection strings or fixture data into docs.

## 6. Open questions (decisions needed)

| # | Question | Why it matters | Status |
| - | -------- | -------------- | ------ |
| Q1 | **Where do the output docs live?** Inside each target repo (`docs/`), or in a separate documentation repo that covers one or several repos? | Changes link resolution, CI, the gate's config, and whether a system map is needed. | **decided 2026-12-10: separate docs repo** (§6.1) |
| Q2 | **Describe only, or describe + assess?** Should the kit also produce a gap report against the baseline standards (architecture boundaries, DoD, security, testing)? | Decides whether ENGINEERING_STANDARDS / TESTING / SECURITY / DEPLOYMENT are carried as lenses or dropped. | **decided 2026-12-10: describe and assess** (§6.2) |
| Q3 | **Who is the primary reader?** New engineers onboarding, AI agents picking up work, stakeholders/operators, or all of these? | Sets depth and which docs are core vs. optional (e.g. product overview vs. deploy contract). | **decided 2026-12-10: all of them** (§6.3) |
| Q4 | **Is the end state "adopt the baseline process"?** I.e. once documented, does the repo carry on under `baseline-starter`'s build process (roadmap, slices, status reports)? | If yes, the output tree should match the starter's tree so a repo can move over without renaming everything. | **decided 2026-12-10: docs are the end goal** (§6.4) |
| Q5 | **Tooling ambition:** markdown templates + the docs gate only, or also generators/extractors (route tables, schema, env vars)? | Scope and effort. The starter is deliberately stdlib-Python-only. | open |
| Q6 | **Relationship to `baseline-starter`:** a one-time fork that drifts freely, or shared pieces kept in sync (e.g. `check-docs.py`, status ladder, ADR rules)? | Avoids two diverging copies of the same gate and spine. | **decided 2026-12-10: fork + drift report** (§6.5) |
| Q7 | **Worked example:** which real repo do we document as the `examples/` walkthrough? (Small, ideally public, or one of yours that's safe to quote.) | Replaces TaskJot. The kit's claims should be tested against a real input. | **decided 2026-12-10: Budgeteer** (`Sandbox/budgeteer`, `wes-cutting/budgeteer` @ `798eccd`); trial docs repo at `Docs/budgeteer-docs` |
| Q8 | **Other sibling sources:** should `web-app-docs-framework` (sibling repo) and `../baseline-starter-from-budgeteer/` feed this too? | `web-app-docs-framework` already has traceability and single-source-of-truth principles and profile-based modularity, which might be worth borrowing. Not reviewed in depth yet. | open |
| Q9 | **Code-link form:** links to files in a local checkout of the target repo (checkable offline), or web links pinned to a commit SHA (clickable anywhere, needs network to check), or both? | Follows from Q1: decides what the gate resolves and what a reader can click. | **decided 2026-12-10: web links pinned to a commit** (§6.6) |

### 6.1 What the Q1 decision changes

The docs live in their own repo, apart from the code they describe. Consequences for the kit:

- **The system map becomes core**, not multi-repo-only. Even a one-repo docs set needs a front page saying which repo(s) it covers, at which commits, and who owns them.
- **Doc → code links point outside the repo.** The gate needs configured target-repo roots (local checkout paths) and has to report clearly when a checkout is missing, rather than passing silently. Link form decided in Q9 (§6.6).
- **Every doc records which commit of which repo it describes.** The freshness check (has the documented code moved since?) runs by comparing those SHAs to the target repos' current heads.
- **CI lives in the docs repo only.** The starter's `stack` job is dropped. The `docs` job needs read access to the target repos to resolve code links, which means credentials for private repos (the deferred `.env.example` item in §3.1 is probably needed).
- **The target repos aren't touched.** At most, a one-line pointer to the docs repo in each target's README, and only if the owner wants it.
- **Moving a repo onto the `baseline-starter` process isn't a goal** (Q4), so docs living apart from the code raises no migration problem.

### 6.2 What the Q2 decision changes

The kit produces two kinds of output: descriptive docs (what the system is) and assessment reports (how it measures against the baseline standards). Consequences:

- **Description and assessment stay separate.** Descriptive docs state what is, without judging it. Findings go only in assessment reports, which link to the descriptive docs for evidence. That way the description stays trustworthy and usable even when an owner disagrees with a finding.
- **The standards docs become rubrics.** Each rule in `ARCHITECTURE`, `ENGINEERING_STANDARDS`, `TESTING_STRATEGY`, `SECURITY` and `DEPLOYMENT` becomes a checkable item with a result (*meets* / *partly* / *doesn't* / *n/a* / *not checked*) and the evidence behind it. *Not checked* is always listed, never left out, for the same coverage-honesty reason as §2.
- **Core rules and opt-in patterns are scored differently.** The starter already marks its §4 recommended patterns as opt-in (integer money, derive-don't-store, and so on). A repo isn't marked down for skipping an opt-in pattern, only noted. The non-negotiables are scored as such.
- **Assessments are frozen snapshots at a commit.** They reuse the starter's `audit` review type (`REV-` id prefix): never edited after landing, and a re-assessment is a new report. That also gives a before/after record across commits.
- **Findings carry evidence and a severity**, like any other claim (provenance, confidence). A finding the owner says is deliberate becomes an **accepted deviation** with its reason, recorded as a recovered ADR, not a finding.
- **Findings are recommendations, not a backlog.** The docs repo doesn't own the code's work queue. Each report ends with a handoff list the owner can turn into their own tickets.
- **Q6 matters more now.** If the rubric is a copy of the starter's standards, it drifts as the starter evolves. Q6 resolved this: the rubric records the starter commit it came from, and the drift report flags starter changes (§6.5).

### 6.3 What the Q3 decision changes

The docs serve four kinds of reader: engineers joining the project, AI agents picking up work, stakeholders, and operators. The risk with "everyone" is docs that serve nobody well, either one blended voice or the same facts restated four ways. Consequences:

- **One fact, one place; several ways in.** Each fact still lives in exactly one doc. Each reader gets their own **reading path** in the docs map: an ordered list of links, not a separate copy of the content. That keeps the starter's Summary Drift rule intact.
- **Each doc names its primary reader** in its meta table (not in frontmatter, which stays limited to what the gate checks), and is written for that reader. Other readers are welcome but not catered for.
- **Draft reading paths** (to be settled in Phase 2):

| Reader | Needs | Starts at |
| ------ | ----- | --------- |
| Engineer joining | What it is, how to run it, where things live, why it's shaped this way | System map → getting started → as-built architecture → domain/data/interfaces → ADRs |
| AI agent | The same as an engineer, plus provenance and confidence on every claim, and a resumable entry point | An agent guide in the docs repo (`CLAUDE.md`) → newest status report → system map → the docs for the area it's working on |
| Stakeholder | What it does, for whom, how healthy it is, what needs attention | Product overview → latest assessment summary |
| Operator | How to deploy, configure, monitor, back up and restore it, without the source | Deploy contract → operations (NFR) |

- **Assessment reports get a plain-language summary at the top** for stakeholders (overall health, top findings), above the detailed findings engineers and owners act on.
- **Agents read the same docs as people.** No separate agent-only copy. What agents need extra (provenance, confidence labels, stable ids, a resume point) helps people too.
- **Right-sizing still applies.** Not every repo needs every doc. A library with no UI and no deployment skips the screen inventory and deploy contract. Its reading paths are shorter, but every reader still has one.

### 6.4 What the Q4 decision changes

The kit's job ends at documentation and assessment. It doesn't hand a repo over to the `baseline-starter` build process. Consequences:

- **The output tree doesn't have to match the starter's.** The numbering and folders in §4.3 can be shaped purely around the four readers (§6.3).
- **The build-process parts of the starter are dropped**, not adapted: the "start a new project" kickoff prompt, vertical-slice and gate-wiring rules, and the forward-looking parts of feature/UX specs (user stories, acceptance criteria for work not yet built). Process for *the docs work itself* stays: the documentation plan, one area per session, status reports, kit feedback.
- **"Docs change in the same commit as the code" can't apply.** The code teams aren't working under this kit, and the docs live in another repo. Keeping docs current depends on the **freshness check** (§6.1): it flags docs whose documented commit has fallen behind, and those areas get re-documented. That makes the freshness check core rather than optional (affects Phase 5).
- **ADRs in the docs repo record decisions about the code that were recovered after the fact**, including the accepted deviations from assessments (§6.2). The docs repo doesn't make new decisions for the code.
- **Assessment findings stop at the owner handoff list** (§6.2). Following them up is the owner's process, not the kit's.

### 6.5 What the Q6 decision changes

This kit is forked from `baseline-starter` once, with a record of where each piece came from, and a small script reports what has changed upstream since. Consequences:

- **An upstream manifest.** A file in the kit lists every file (or section) taken from the starter: its source path, the starter commit it was taken at, and how it was used (*reused*, *adapted*, *turned into a rubric*). That's what the disposition table in §3 becomes once files are actually copied.
- **A drift report script.** Stdlib Python, like the docs checker. For each manifest entry it runs a git diff on the starter checkout between the recorded commit and the current one, and lists the files that changed. It **reports; it doesn't fail** the gate, because a change in the starter isn't a defect in this kit.
- **Pulling a change is a deliberate act.** Review the drift, port what applies, then bump the recorded commit in the manifest. Changes that only make sense in the starter are noted in the manifest as declined, so they don't come up again on every run.
- **The assessment rubrics name their starter commit.** Each assessment report therefore states which version of the standards it was scored against (§6.2).
- **Lessons go back up through `KIT_FEEDBACK.md`.** Improvements to shared pieces (e.g. the docs checker) found here are logged there for porting back to the starter.
- **Not decided yet:** whether docs repos created *from this kit* track the kit the same way. Same mechanism would work; decide when the first real docs repo exists.

### 6.6 What the Q9 decision changes

Doc → code links are web links pinned to a full commit, for example `https://<host>/<org>/<repo>/blob/<40-char-sha>/<path>#L10-L20`. Consequences:

- **The docs check verifies them offline.** CONFIG maps each `<host>/<org>/<repo>` to a local clone. The check confirms the commit exists in that clone and the file exists at that commit (`git cat-file -e <sha>:<path>`), and that the line range is within the file. No network or code-host credentials needed in the check itself.
- **It fails loudly** when a clone isn't configured or present, when the commit isn't in the clone (the message says to fetch), or when the file or lines don't exist at that commit.
- **Only full commit hashes count as pinned.** Links to a branch (`/blob/main/...`) or a short hash fail the check: a branch link silently changes meaning as the code moves.
- **Other hosts work through a URL pattern** in CONFIG, so GitHub, GitLab or a self-hosted server can each be mapped.
- **Freshness becomes precise.** The system map records the documented commit for each repo. The freshness check diffs that commit against the repo's current head, limited to the files a given doc actually links to. A doc goes stale only when code it cites has changed, not whenever anything in the repo changes.
- **Moving a doc to a newer commit means rewriting its link hashes.** That's tedious by hand, so a helper that re-pins one repo's links after the area is re-verified is a likely tool (falls under Q5).
- **Links are evidence, not content.** Stakeholders and operators may not have access to private code hosts, so every doc has to make sense without clicking through (follows from Q3).

## 7. Implementation plan

Each phase ends with a short status entry in §9 and a stop for review, following the starter's "one block per session" rule.

### Phase 0: Inventory the source kit ✅

- [x] Read every file in `baseline-starter` (root, `docs/`, `templates/`, `scripts/`, `.github/`, `examples/`).
- [x] Propose a disposition for each (§3).
- [x] List the new materials (§4) and anti-patterns (§5).
- [x] Raise the open questions (§6).

### Phase 1: Decide the shape ✅

- [x] Record the Q1 answer in §8 (separate docs repo).
- [x] Record the Q2 answer in §8 (describe and assess).
- [x] Record the Q3 answer in §8 (all four readers).
- [x] Record the Q4 answer in §8 (docs are the end goal).
- [x] Fix the output docs-repo layout (§4.3) and the kit's own layout (in [`README.md`](README.md)).
- [x] Write the kit `README.md` skeleton with the layout tree.
- [x] Review the six layout decisions in §4.3 (accepted 2026-12-10).

### Phase 2: Spine and conventions ✅

- [x] Start the upstream manifest: [`UPSTREAM.md`](UPSTREAM.md), six rows so far, all at starter commit `8b598d5`.
- [x] Adapt `00_WAYS_OF_WORKING.md` → documentation spine: [`docs/00_WAYS_OF_WORKING.md`](docs/00_WAYS_OF_WORKING.md) (status `Proposed` until the worked example tests it).
- [x] Rewrite [`CLAUDE.md`](CLAUDE.md), [`CONTRIBUTING.md`](CONTRIBUTING.md), [`ORIGIN.md`](ORIGIN.md).
- [x] Write the docs map, [`docs/README.md`](docs/README.md), with one reading path per reader.
- [x] Review the Phase 2 conventions logged in §8 (accepted 2026-12-10).

### Phase 3: Front door ✅

- [x] Recon guide: [`templates/RECON-GUIDE.md`](templates/RECON-GUIDE.md).
- [x] Repo inventory template (with coverage map): [`templates/INVENTORY-TEMPLATE.md`](templates/INVENTORY-TEMPLATE.md).
- [x] Owner-interview guide: [`templates/OWNER-INTERVIEW-GUIDE.md`](templates/OWNER-INTERVIEW-GUIDE.md).
- [x] Kickoff prompts (document a system, resume): [`KICKOFF-PROMPT.md`](KICKOFF-PROMPT.md).
- [x] Review the Phase 3 decisions logged in §8 (accepted 2026-12-10).
- **Known gap:** recon's outputs include the system map and documentation plan, whose templates (`SYSTEM-MAP-TEMPLATE.md`, `DOC-PLAN-TEMPLATE.md`) arrive in Phase 4. A full recon dry-run needs those, so it waits for Phase 4 or the worked example.

### Phase 4: Output templates

Split into three reviewed clusters, following the starter's "port in reviewed clusters" rule. 4a comes first because it's everything a trial run needs: recon through to the first documented area (getting started).

#### 4a: recon outputs, session handoffs, first area ✅

- [x] System map: [`templates/SYSTEM-MAP-TEMPLATE.md`](templates/SYSTEM-MAP-TEMPLATE.md).
- [x] Documentation plan + history: [`templates/DOC-PLAN-TEMPLATE.md`](templates/DOC-PLAN-TEMPLATE.md), [`templates/DOC-PLAN-HISTORY-TEMPLATE.md`](templates/DOC-PLAN-HISTORY-TEMPLATE.md).
- [x] Status report: [`templates/STATUS-REPORT-TEMPLATE.md`](templates/STATUS-REPORT-TEMPLATE.md).
- [x] Probe report: [`templates/PROBE-REPORT-TEMPLATE.md`](templates/PROBE-REPORT-TEMPLATE.md).
- [x] Getting started, verified by running it: [`templates/GETTING-STARTED-TEMPLATE.md`](templates/GETTING-STARTED-TEMPLATE.md).
- [x] Docs repo front page: [`templates/README-TEMPLATE.md`](templates/README-TEMPLATE.md).
- [x] Kit-feedback stub: [`docs/KIT_FEEDBACK.md`](docs/KIT_FEEDBACK.md) (was missing from the plan).
- [x] Review the 4a decisions logged in §8 (accepted 2026-12-10).

#### 4b: descriptive area templates ✅

- [x] Light adapts: [domain model](templates/DOMAIN-MODEL-TEMPLATE.md), [data model](templates/DATA-MODEL-TEMPLATE.md), [interfaces](templates/INTERFACES-TEMPLATE.md), [deploy contract](templates/DEPLOY-CONTRACT-TEMPLATE.md).
- [x] ADR meta docs: [`docs/adr/README.md`](docs/adr/README.md), [`ADR-0000`](docs/adr/ADR-0000-record-decisions.md), [`ADR-TEMPLATE.md`](docs/adr/ADR-TEMPLATE.md).
- [x] Heavier adapts: [product overview](templates/PRODUCT-OVERVIEW-TEMPLATE.md), [capability](templates/CAPABILITY-TEMPLATE.md), [screen inventory](templates/SCREEN-INVENTORY-TEMPLATE.md), [operations](templates/OPERATIONS-TEMPLATE.md).
- [x] New: [as-built architecture](templates/ARCHITECTURE-TEMPLATE.md).
- [x] Applied the Phase 2 authoring rule: 33 plain-text mentions of now-existing templates and docs turned into links across the carried docs.
- [x] Review the 4b decisions logged in §8 (accepted 2026-12-10).

#### 4c: assessment ✅

- [x] Rubrics: [index and scoring rules](docs/rubrics/README.md), [architecture](docs/rubrics/architecture.md) (9 items), [engineering](docs/rubrics/engineering.md) (25), [testing](docs/rubrics/testing.md) (17), [security](docs/rubrics/security.md) (19), [deployment](docs/rubrics/deployment.md) (15). 85 items in all, each with a stable id, core / opt-in kind, *applies when*, evidence to look for, typical severity and starter source.
- [x] Assessment-report template: [`templates/ASSESSMENT-TEMPLATE.md`](templates/ASSESSMENT-TEMPLATE.md).
- [x] Review the 4c decisions logged in §8 (accepted 2026-12-10).

### Phase 5: Gate and CI

Split into three reviewed clusters, like Phase 4.

#### 5a: port the gate, green on the kit ✅

- [x] Ported [`scripts/check-docs.py`](scripts/check-docs.py) with this kit's CONFIG: types and id prefixes, every template destination, the readme guides read in place, `repos/` never scanned.
- [x] B2 fixed: project-only links are an exact file list plus the per-system folders as folders only.
- [x] B1 fixed: names in layout comments are ignored.
- [x] README layout lists **only files that exist** (decision below); planned files are named in a "Still to come" line instead.
- [x] Kit-only rule: only the kit README may link `CONVERSION-TRACKER.md` / `UPSTREAM.md` (permitted when absent, e.g. as `KIT-README.md` in a docs repo); any other file linking them fails.
- [x] Relative links to code fail everywhere (the starter's dated-record exception dropped, per §4.5 of the spine).
- [x] New rule: links that resolve outside the repo fail even if the target exists locally. Found by simulating a fresh docs repo; fixed five sibling-repo links in the kit README, this tracker and `UPSTREAM.md` (B4).
- [x] Self-test [`scripts/test-check-docs.py`](scripts/test-check-docs.py): 32 cases; the 12 new ones were each run against the starter's unmodified gate (or the pre-change gate) and seen to fail first. One new case was rewritten because it passed on the starter for the wrong reason.
- [x] `LICENSE` (identical), `.editorconfig` (+ Python rule, B3), `.gitignore` (leads with `/repos/` and `/private/`).
- [x] Gate result: **PASS** on the kit itself (39 files, 13 permitted project-only links), **PASS** on a simulated fresh docs repo (kit-only files removed, README renamed, a clone in `repos/`), self-test OK.
- [x] Review the 5a decisions logged in §8 (accepted 2026-12-10).

#### 5b: code-link checks and sourcing checks ✅

- [x] Pinned code links: `CODE_HOSTS` (GitHub and GitLab patterns; add self-hosted servers there) and `CLONES_DIR` in the gate's CONFIG. Each file link on a configured host must use a full commit hash; the gate checks offline that the clone exists at `repos/<org>/<repo>/`, the commit is in it, the file exists at that commit, and an `#L` range fits. Failures say what to do (clone, fetch, use the full hash). PR, issue and other links on the same host are ordinary links. A repo path containing `..` is rejected (it could point git at the docs repo itself).
- [x] Relative links into `repos/` fail ("cite code with a pinned link instead").
- [x] Freshness report: per doc, the files it cites are diffed between the cited commit and the clone's `origin/HEAD`; stale docs are listed with the changed files. Report only, never fails. A clone with no `origin/HEAD` is reported with the command to fix it.
- [x] Self-test: 48 cases. The 16 new ones ran against throwaway git repos; with empty stubs in place, the 8 that expect a failure failed on behaviour (the 7 negative controls passed, as they should). One escape test first passed for the wrong reason and was sharpened until it failed on the real hole.
- [x] End to end on a simulated docs repo citing a local clone of `baseline-starter`: valid citations PASS; after upstream changed one cited file, the freshness report named exactly that doc and file and the gate still passed; a branch link, a short hash, a line past the end and a missing clone each failed with a usable message. `baseline-starter` itself untouched (clean, still `8b598d5`).
- [x] **Sourcing check: owner chose A + B** (options below). A, label format, fails the gate: only `(inferred)` and `(confirmed: <name>, <YYYY-MM-DD>)` with a real date; variants such as `(confirmed)`, `(Inferred)`, `(verified)`, `(observed)` fail, while ordinary prose in parentheses ("verified by running them") doesn't; inline code, fences and `<placeholders>` are skipped. B, sourcing report, never fails: `##` sections of descriptive docs with no code citation, probe link or *valid* label are listed; *Open questions*, *Where to go next* and *Outputs and next steps* are exempt. 14 tests, written first (7 failed on behaviour against stubs, 7 negative controls passed). First run on the kit failed on 5 of the kit's own labels (`(confirmed: …)` in three templates, `(observed)` and `(verified)` used as prose); all fixed. End to end, B listed exactly the bare section and the one whose only label was malformed, and A failed that label. Self-test now 62 cases.
- [ ] Revisit option C (section rule for Verified/Confirmed docs) after the worked example shows how noisy B's report is (owner, Phase 6).
- [x] Review the 5b decisions logged in §8 (accepted 2026-12-10).

**Sourcing-check options.** The spine says an uncited, unlabelled claim about behaviour is a defect (§4.2). A gate can't tell a behavioural claim from any other sentence, so any check is a proxy. The options, from least to most noise:

| Option | What it checks | Fails the gate? | Noise | Catches |
| ------ | -------------- | --------------- | ----- | ------- |
| A. Label syntax | Every `(confirmed…)` label has a name and a `YYYY-MM-DD` date; `(inferred)` is spelled exactly so; no other `(confirmed)` / `(verified)` variants. | yes | very low | Confirmations nobody can trace; labels the other checks can't see. |
| B. Sourcing coverage report | For descriptive doc types, per `##` section: does it contain at least one code citation, probe link or label? Sections such as *Open questions* are exempt. Prints a per-doc list of sections with none. | no (report) | low, because it never blocks | Silent drafting from memory: whole sections with no evidence. |
| C. Section rule | Same as B, but a section with no citation or label fails, for docs at `Verified` or `Confirmed` status only. | yes, for Verified/Confirmed | medium: short sections like a one-line overview would need a label or an exemption | The same as B, enforced at the point a doc claims to be checked. |
| D. Sentence-level | Every sentence in certain sections must carry a citation or label. | yes | high | In principle everything; in practice it trains people to sprinkle labels. |

**Recommendation: A + B now**, and revisit C after the worked example (Q7) shows how noisy B's report actually is on a real system. A is cheap and blocks the one thing that is clearly wrong (an unattributable confirmation). B makes the gap visible without blocking. D is not recommended.

#### 5c: CI, PR template, drift report ✅ (pending review)

- [x] [`scripts/fetch-repos.py`](scripts/fetch-repos.py) (carried): clones (without a checkout) or fetches every repo the docs cite, into `repos/`, read from the citations themselves; refreshes `origin/HEAD`; fails loudly with git's error rather than skipping a repo. Shares one code-link parser with the gate (`code_link_parts`), so both agree on what a citation is. **Limit:** it can't bootstrap, since nothing is cited before recon; the first clones are made by hand (now said in `CLAUDE.md`).
- [x] [`.github/workflows/gate.yml`](.github/workflows/gate.yml): self-test → fetch-repos → gate on push/PR, `contents: read` only. Private repos via an optional `DOCS_REPOS_TOKEN` secret (github.com rewrite; other hosts need their own line). No `.env.example`: local runs use the person's own git credentials.
- [x] [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md): the documentation Definition of Done, the gate and its two reports, coverage and safety, summaries, plus assessment-only checks.
- [x] [`scripts/check-upstream.py`](scripts/check-upstream.py) (kit-only) + [`scripts/test-check-upstream.py`](scripts/test-check-upstream.py): reads `UPSTREAM.md`, reports each starter source changed since its recorded commit (with the commits), skips declined changes unless the source changed again, stops only on a missing checkout or an unknown commit. The starter location is a required argument.
- [x] Tests first for both scripts against throwaway git repos (fetch-repos offline via git's `insteadOf`): 4 + 5 behavioural tests failed against stubs, negative controls passed. Now 67 gate/fetch cases and 6 drift cases, all OK.
- [x] Simulated the CI steps on the docs-repo simulation: fetch-repos cloned the cited repo from scratch, then fetched on a second run; the gate verified the citation against the fresh clone and reported freshness and sourcing as expected. Workflow YAML parses (1 job, 5 steps, 3 triggers).
- [x] Real drift-report run against the actual `baseline-starter`: 40 rows, 41 sources, 0 changed (correct; the starter is still at `8b598d5`).
- [ ] **Not verified:** the workflow has not run on GitHub Actions (no hosted run is possible from here). Actions are pinned by tag (`@v4`, `@v5`), not by commit hash; pinning them by hash is the safer choice once the kit has a home (logged as a carry).
- [ ] Review the 5c decisions logged in §8 (owner).

### Phase 6: Worked example and trial run

Trial repo: **Budgeteer** (`Sandbox/budgeteer`, on `main` at `798eccd`, no local changes), documented in a separate docs repo at `Docs/budgeteer-docs` (sibling of this kit; named, not linked, per the outside-the-repo rule). Set up exactly as the kickoff prompt says: kit copied without kit-only files, README renamed `KIT-README.md`, Budgeteer cloned from the local checkout into `repos/wes-cutting/budgeteer/` (tracked files only; the gitignored `data/` and extraction outputs are not in the clone).

- [x] **BGT-R01 recon** (2026-12-10): inventory, system map skeleton, documentation plan + history, recon status report, kit feedback. Gate PASS on the trial repo with **97 pinned code citations verified** against the clone; about 45 of 563 tracked files read or searched; no secrets or real data found in tracked files by the checks used (not a full scan); one stale-comment contradiction found and recorded with both sides cited. Budgeteer itself untouched.
- [x] **Trial kit feedback** (in `Docs/budgeteer-docs/docs/KIT_FEEDBACK.md`, K1–K7). The important one, **K1: the kit assumes an undocumented system**; Budgeteer has 217 docs of its own, and the kit has no *existing docs strategy* (adopt and link / supersede / ignore). Others: a *searched* coverage state (K2), the sourcing report flagging coverage maps (K3), a mechanical sensitive-material scan step for recon (K4), plan-prefix collisions (K5), bundled kit material (K6), local clones (K7).
- [x] **Option C evidence**: across three docs, the sourcing report listed 3 sections; 2 are measurements or summaries of measurements (coverage), 1 is a real gap (unconfirmed ownership). A failing section rule would have failed two correct sections. Leaning: keep B as a report; fix K3 instead.
- [x] **BGT-R02 owner interview** (2026-12-10): Q2, Q3, Q5–Q7, Q10 answered; Q1, Q4, Q8, Q9, Q11 open. Key answer: Budgeteer's own docs are maintained, so areas **verify and link** them (a live answer to K1). Found while recording: the deployment runs from a separate repo, labs-hub, at release `v0.2.0`, per the repo's own deploy contract. Trial gate PASS, 102 citations.
- [ ] `BGT-A01` getting started, verified by running it.
- [x] **Folded K1 back into the kit** (2026-12-10): spine §4.8 *Existing docs in the target repos* (adopt / supersede / ignore, owner decides, adopted docs verified then linked with pinned links, never copied, and tracked by the freshness check); §4.3 now counts the target repo's own ADRs and design docs as a written source for rationale, never for behaviour; §7 and the plan template put the owner interview before the first area when the repo has substantial docs; Definition of Done gains a strategy check; new anticipated anti-pattern *Shadow Docs* (spine §11, `ORIGIN.md`, kit-feedback stub). Recon guide §4.10 sizes up existing docs and proposes a strategy; inventory template gains a *Proposed strategy* column; interview guide gains theme 4.3 (renumbered 4.4–4.9, no references broke). Gate PASS and self-test OK on the kit. The changed carried files were copied into the trial repo by hand (the first case of a docs repo following kit changes, §6.5's open item); trial gate PASS.
- [x] **BGT-A01 getting started** (2026-12-10): verified by running every step in a throwaway clone (PROBE-01): install, config, seed, both dev servers, first user (setup **then** login), CORS, `npm test` and `npm run test:e2e`. On Node 20: 495 unit/integration and 142 end-to-end tests pass; **on Node 24, 11 web tests fail** (20 and 22 pass), confirmed by rerunning on each version. A02 and A03 folded in. First front page written. Trial gate PASS, **130 citations**. The label check (option A) caught three malformed labels of my own in this round, more evidence it earns its place.
- [x] **BGT-A04 sign-in and household scoping** (2026-12-10): capability doc adopting Budgeteer's ADR-0009 and first-run spec after checking them; most behaviour pinned by Budgeteer's own passing tests, the untested gap (ledger data across households) checked by PROBE-02 (another household's accounts answer `404`, like nonexistent ids). Four ADR-vs-code differences listed for the owner. Trial gate PASS, **208 citations**. The label check caught a fourth pseudo-label. Note for the kit: *adopt* worked well here, because "pinned by a test?" plus a passing run turned many claims into observed facts without new probes.
- [x] **BGT-A05 backup, export, reset and restore** (2026-12-10): capability doc adopting Budgeteer's API contract, deploy contract §7 and README. PROBE-03 ran export → reset → restore on both paths: the export carries no sign-in data, restore refuses a non-empty store, a PGlite reset leaves no way in until `/setup`, the in-place (Postgres-path) reset keeps logins, and the round trip is exact. Found: any member can download the full backup, unlike ADR-0009's "CLI-only". The *Bug-as-Behaviour* guard worked on a UTC-dated filename that turned out to be deliberate. Trial gate PASS, **263 citations**.
- [x] **BGT-A06 money and allocation** (2026-12-10): capability doc with a *where is each rule enforced* table (domain / service / database / UI only), adopting ADR-0003, ADR-0004 and the domain model. The domain model matches the code; ADR-0003's exact-split rule is outdated. PROBE-04 found the API accepts allocations on a transfer leg, a documented invariant enforced only by the UI; recorded as an open question, not a verdict. Trial gate PASS, **348 citations**. Kit note: the domain-model template's *enforced where* column was the most useful single idea in this area.
- [x] **BGT-A07 deployment** (2026-12-10): deploy contract adopting Budgeteer's DEPLOY_CONTRACT and ADR-0008. PROBE-05 checked the compose files' promises **without starting anything** (`docker compose config` under a hostile environment): 19/19, after fixing a malformed check of my own. A diff over the image's build inputs showed the deployed `v0.2.0` and the documented commit serve the same code. Not checked: the image, registry, digests, attestation, running host (downloads or daemon needed; no permission asked, since nothing required it yet). Two contradictions inside Budgeteer's contract found (stale digest in its pin example; `CORS_ORIGINS` default is the compose file's, not the image's). Trial gate PASS, **412 citations**. Kit note: the kit's DEPLOYMENT rubric idea "prove isolation statically" worked as written.
- [x] **BGT-A08 accounts and reconciliation** (2026-12-10): capability doc adopting the accounts and reconcile specs and domain model; all matched the code and tests. PROBE-06 found that archiving an account (which has no spec) blocks only transfers. Trial gate PASS, **468 citations**. Kit note: linking the already-documented transaction and transfer behaviour to the money doc, instead of repeating it, kept this area small (the *one fact, one place* rule working across capability docs).
- [x] **BGT-A09 recurring transactions and templates** (2026-12-10): capability doc adopting the recurring and templates specs and domain model; one spec contradiction (the 600-occurrence catch-up cap). PROBE-07 also found a `500` on impossible calendar dates. Trial gate PASS, **533 citations**. Kit note: zsh word splitting bit again in a spot-check loop (logged in the trial as K11; earlier wrongly called K10).
- [x] **BGT-A10 budget tracking** (2026-12-10): the original A10 was sized too big and **split** in the trial plan into A10 (budget tracking), A12 (forecast and pay periods), A13 (debts and net worth) and A14 (screen inventory); split awaiting review. Capability doc adopting four specs; PROBE-08 found allocated transfer legs counting as spend, against the specs. Trial gate PASS, **592 citations**. Kit notes: K12 (no rule for splitting a plan item); the gate's ragged-row check caught a `|` inside inline code.
- [x] **BGT-A12 forecast and pay periods** (2026-12-10): the owner approved the A10 split. Capability doc adopting three specs, which match the code; PROBE-09 found targets aren't netted against bills on other accounts (every Budgeteer test uses one account). Trial gate PASS, **660 citations**. Kit note: probing the *gather* (what inputs a pure function receives) found what the pure-function tests couldn't; worth a line in the probe guidance.
- [x] **BGT-A13 debts and net worth** (2026-12-11): capability doc adopting two specs plus the API contract's net-worth section (net worth has no spec: the existing-docs strategy had to accept a non-spec source). PROBE-10 found the debt sign convention lives only in code comments. Trial gate PASS, **726 citations**. Kit note: a cross-area pattern (settings attachable to archived things) surfaced in A10 and A13; the kit has no place to collect patterns across capability docs before the assessment, so it went into the status report's carried items.
- [x] **BGT-A14 screen inventory, part 1** (2026-12-11): sized too big and **split** into A14/A15/A16, one shared doc `ux/web.md`; split awaiting review. Part 1 maps all 18 routes and the navigation and details the shell, sign-in, setup, dashboard, quick add, needs allocation and users. PROBE-11 was the trial's first **running-UI probe** (built-in browser, throwaway servers): error states that keep a stuck loading placeholder. Trial gate PASS, **787 citations**. Kit notes: K13 (screen-inventory template needs a "Detailed in" column for parts); the kit's probe template worked unchanged for a browser probe.
- [x] **BGT-A15 screen inventory, part 2** (2026-12-11): split approved. Seven ledger and planning screens detailed in `ux/web.md`; PROBE-12 (browser) found the failed-load pattern on all seven and misleading content on two. Trial gate PASS, **831 citations**. Kit note: this item was interrupted by a usage limit mid-way; a short gitignored working-notes file (`private/`) made the resume clean. Worth a line in the spine: when a session may be cut off, write working notes to the gitignored path before the long step.
- [x] **BGT-A16 screen inventory, part 3** (2026-12-11): the nine Insights views; the inventory `ux/web.md` is complete and Verified, and on the engineer and stakeholder reading paths. PROBE-13 (browser): Insights views handle errors better than the rest (no stuck placeholder); the forecast page is narrower than its API. Trial gate PASS, **849 citations**. Kit note: the docs map's reading paths have used generic names since recon; the kit says to replace them "when a docs repo starts", but the files they name only appear at the system-level step, so the instruction should say to replace each name as its doc lands.
- [x] **BGT-A11 architecture and domain model** (2026-12-11): sized and **split** into A11 (architecture, domain model) and A17 (product overview, operations); split awaiting review. Both docs adopt Budgeteer's maintained equivalents section by section; PROBE-14 showed the lint-enforced layer boundaries hold and bite. Budgeteer's domain model is out of date in four places. Docs map reading paths now link real files. Trial gate PASS, **916 citations**. Kit notes: K14 (templates should offer "adopt the target's maintained equivalent"); the label check (A) caught my own `(observed)` label again.
- [x] **BGT-A17 product overview and operations** (2026-12-11): split approved; **every documentation item in the trial is done.** PROBE-15 found the container health check never reaches the database, and that our own Verified deploy contract (A07) had said it did; corrected in the same change. Trial gate PASS, **953 citations**. Kit notes: K15 (High: health checks are behaviour claims and must be probed, not read); the label check caught a nested label of mine.
- [x] **BGT-X01 assessment, part 1** (2026-12-11): the **first real use of the rubrics and assessment template.** Assessment split by rubric into X01 (architecture, testing), X02 (engineering), X03 (security, deployment); split awaiting review. Architecture 7 meets, 1 not checked (awaits the owner); testing 11 meets, 4 partly, 2 doesn't; five findings (one medium). PROBE-16 (config at startup). Corrected the screen inventory's setup-scan claim. Trial gate PASS, **972 citations**. Kit notes: K16 (rubric overlaps, TST-14 ambiguity, template §7 deletion vs the gate's numbering rule, macOS `timeout`).
- [x] **BGT-X02 assessment, part 2: engineering** (2026-12-11): split approved. Core 6 meets, 6 partly, 1 not checked; opt-in 8 meets, 3 partly, 1 not checked; five findings (three medium). Corrected a second wrong claim in Verified docs (no correlation ids: there are). Trial gate PASS, **986 citations**. Kit notes: K17 (ENG-12/TST-06 overlap; ENG-06 needs a tool; assessments act as a second verification pass and should correct the descriptive docs in the same change).
- [x] **BGT-X03 assessment, part 3: security and deployment** (2026-12-11): **the trial's whole plan is complete.** Security 16 meets, 1 partly, 2 not checked (await the owner); deployment 6 meets, 5 partly, 1 doesn't, 1 n/a (+2 opt-in meets). Seven findings, one high (manual backups, restore never done live). PROBE-17: a history-wide secret scan (none real, values masked) and `npm audit` with the owner's permission (7 high in production deps). Report kept owner-only and off the reading paths until fact-checked. Trial gate PASS, **1,000 citations**. Kit notes: K18.
- [x] **Fold-back Group 1, verification rigour** (2026-12-11): K15 (deploy-contract health checks must be run or traced; a *How it was checked* column), K10 (spine §6 and probe checklist: leave the machine as found, and check), K11 and K16's time-limit part (portable shell guidance in the probe template), K17's "assessment corrections update the descriptive doc" (spine §9), and the tracker note "probe what a pure function is fed" (probe template). Spine §5.3 gains a DoD item for claims about checks, mirrored in the status-report template; spine §11 and `ORIGIN.md` gain the first **seen** failure mode, *Proxy-for-Behaviour Claim*. Kit gate PASS; self-tests OK.
- [x] **Fold-back Group 2, recon and existing docs** (2026-12-11): K3 (the sourcing report skips sections whose title starts with "Coverage"; two tests written first, one seen failing for the right reason, plus a guard that a body mention doesn't exempt; **69 checker tests**), K2 (coverage states *read · searched · listed · not read*, recon guide and inventory), K4 (recon §4.13 *Sensitive material*: names, shapes, a masked history search, and what it isn't; an exit criterion; the inventory says how it looked), K6 (recon §4.1: bundled process material out of scope, confirmed with the owner), K7 (`CLAUDE.md`: local-checkout clones fetch from that path), K9 (getting-started: results by runtime version, CI's version first), K14 (architecture §7 adopts the target's maintained ADRs; both architecture and domain-model templates gain a *Related* row for adoption). Kit gate PASS; self-tests OK.
- [x] **Fold-back Group 3, planning and session mechanics** (2026-12-11): K5 (plan prefix the system doesn't already use), K12 (size before starting; split into new ids with a dated note; do the first part; flag for review), K8 (README template: link only what exists, otherwise "not yet written: <id>"), the reading-paths note (docs map: replace each name as its doc lands), K13 (screen-inventory template: done in parts, a *Detailed in* column and a "not checked (later item)" row), working notes before a long step (spine §10, gitignored `private/`), and patterns across areas (status-report template: a *Seen before?* column, so the assessment scores a pattern once). Kit gate PASS; self-tests OK.
- [x] **Fold-back Group 4, assessment and rubrics** (2026-12-11): K18's **owner-only rule** in the checker (an optional `access: owner-only` frontmatter key; such a doc can't be linked from `README.md` or `docs/README.md`; any other value fails): six tests written first against a stub, three seen failing on their assertions; **75 checker tests**; then shown working on the trial, where it caught the front page linking the security report. Rubrics: ARC-03 "equivalent separation", TST-14's two cases, ENG-06 no-install fallback, **ENG-12 retired** in favour of TST-06, DEP-12 applies to any production system (no alerts is `doesn't`), SEC-13 names its parameter reference, each file with a dated *Changes* note. Assessment template: §7 "n/a: first assessment", the owner-only mechanics; spine §4.4 (the `access` key) and §9. Kit gate PASS; self-tests OK. **All trial feedback (K1–K18) is now folded.**
- [ ] Decide what of the trial becomes the kit's `examples/` (an excerpt, with permission to quote).
- [ ] Gate green on the kit itself after each fold-back.

## 8. Decision log (append-only)

| Date | Decision | Source |
| ---- | -------- | ------ |
| 2026-12-10 | Start the documentation kit as a sibling of `baseline-starter`, reusing its materials where they fit. | Kickoff request |
| 2026-12-11 | **Diagrams: Mermaid first, Excalidraw by exception.** A carried guide ([`templates/DIAGRAM-GUIDE.md`](templates/DIAGRAM-GUIDE.md)) says which diagram fits which doc; every diagram has an evidence table below it (one cited row per edge, nothing only in the picture), because the gate skips fenced blocks and can't read images. Excalidraw diagrams are committed as `.excalidraw.svg` with the scene embedded, in `docs/diagrams/`. No generator or rendering tooling: **Q5 stays open**. Chosen over a process-only Excalidraw guide and a stdlib Excalidraw generator. The trial produced no diagrams, so this is a new feature, not trial feedback. | User (chose option C of three the agent proposed) |
| 2026-12-11 | **Kit fold-back in four groups**, one per session: (1) verification rigour, (2) recon and existing docs, (3) planning and session mechanics, (4) assessment and rubrics. Group 1 first because K15 is the one High item. The fact-check of the trial's three assessment reports stays open alongside. | User (approved the agent's proposal) |
| 2026-12-10 | **K1 fold-back:** an existing-docs strategy per area (adopt and link / supersede / ignore), decided by the owner after recon; the target repo's own ADRs and design docs count as a written source for rationale, never for behaviour; owner interview before the first area when the repo has substantial docs; new anti-pattern *Shadow Docs*. | Agent proposal from the trial, pending review |
| 2026-12-10 | **Owner chose to fold K1 back before continuing the trial.** | User |
| 2026-12-10 | **Q7: Budgeteer** is the trial system; the trial docs repo lives at `Docs/budgeteer-docs`, created from the kit as a user would. | User |
| 2026-12-10 | **Phase 5c decisions:** the list of repos to clone is derived from the docs' citations (`fetch-repos.py`), not kept by hand; clones are made without a checkout; a repo that can't be cloned fails the run; CI uses an optional read-only `DOCS_REPOS_TOKEN` and `contents: read` permissions; no `.env.example` (local runs use the person's own git credentials); the drift report requires the starter's location as an argument and only reports; `check-upstream.py` and its test are kit-only. | Agent proposal, pending review |
| 2026-12-10 | **Phase 5b decisions accepted.** | User |
| 2026-12-10 | **Sourcing check: A (label format, fails) + B (sourcing report, report only)**; C to be revisited after the worked example; D rejected. | User |
| 2026-12-10 | **Phase 5b decisions:** code citations are recognised only as file-view links (`blob`/`tree`) on hosts listed in `CODE_HOSTS`, other links to those hosts are ordinary links; a code link is pinned only with a full 40- or 64-character hash; every check runs offline against the clones, and a missing clone or unfetched commit fails rather than being skipped; freshness compares against each clone's `origin/HEAD`, is limited to cited files, and only reports; the gate stops with an error if git isn't installed and the repo cites code; repo paths containing `..` are rejected. | Agent proposal, pending review |
| 2026-12-10 | **Phase 5a decisions accepted.** | User |
| 2026-12-10 | **Phase 5a decisions:** Phase 5 split into 5a / 5b / 5c; the kit README's layout lists only existing files (planned ones go in a "Still to come" line), enforced by the gate; only the kit README may link kit-only files, and those links are permitted when the files are absent; any link resolving outside the repo fails, even if the target exists locally, so sibling repos are named, not linked; relative code links fail everywhere; the gate never scans `repos/`; working notes with real data go in the gitignored `/private/`. | Agent proposal, pending review |
| 2026-12-10 | **Phase 4c decisions accepted.** | User |
| 2026-12-10 | **Phase 4c decisions:** scoring rules live once in the rubrics index, not in each rubric; item ids (`ARC-`, `ENG-`, `TST-`, `SEC-`, `DEP-`) are stable and never reused (dropped items are marked retired); each starter rule is scored in exactly one rubric, with cross-references elsewhere; DrewskiLabs house-style practices (Conventional Commits, trunk-based branching) are opt-in; each item carries an *applies when* condition (drives `n/a`) and a typical severity as a starting point; an opt-in pattern whose absence caused an observed defect is filed under the core item the defect breaks; a result without evidence is `not checked`; deployment items that only an operator can confirm are `not checked` rather than `meets` when unconfirmed; assessment reports name the rubric version they used and are fact-checked by the owner before landing. | Agent proposal, pending review |
| 2026-12-10 | **Phase 4b decisions accepted.** | User |
| 2026-12-10 | **Phase 4b decisions:** descriptive templates describe absence as fact with its coverage ("no alerting config found in the repos in scope") and never say what should be; the capability doc's observed-behaviour table (with evidence and whether a test pins it) replaces acceptance criteria; the screen inventory records each state as handled / not handled / not checked; the product overview reaches `Confirmed` only after a product or business owner reviews it, and states non-goals and direction only when an owner confirms them; deploy-contract operations record whether each was actually exercised; ADRs come in two kinds, recovered decisions (`Inferred → Confirmed`) and accepted deviations (`Confirmed` from the start), and ADR-0000 itself is a kit standard (`Proposed`); new frontmatter types `architecture`, `operations`, `product-overview`, `interfaces`, `screen-inventory`. | Agent proposal, pending review |
| 2026-12-10 | **Phase 4a decisions accepted**; owner chose to continue with 4b before a trial run. | User |
| 2026-12-10 | **Phase 4 split into 4a / 4b / 4c**, each reviewed before the next (starter's "port in reviewed clusters"). | Agent proposal, pending review |
| 2026-12-10 | **Phase 4a decisions:** plan ids `<SYS>-R##` (recon), `<SYS>-A##` (areas, incl. getting started and refreshes), `<SYS>-X##` (assessments); a refresh of a stale area is a new `A##` pointing at the original; the system map's documented-commit table is a human summary, and the freshness check reading each doc's own citations is the source of truth; status reports gain *coverage delta*, *owner input* and *candidate findings* sections; probes carry a safety checklist that must pass before running; getting-started lists only commands actually run, and records where the repo's own instructions differed; `KIT_FEEDBACK.md` tracks whether each anticipated failure mode is actually seen. | Agent proposal, pending review |
| 2026-12-10 | **Phase 3 decisions accepted** as proposed. | User |
| 2026-12-10 | **Phase 3 decisions:** recon is strictly read-only (no build, run or test; running the system is the getting-started probe, the first documented area); recon is one block, optionally split per repo for large systems; owner interviews come only after recon; docs repos carry the whole `templates/` folder (added to the docs map and kit README); prompt text and comment headers are unwrapped, per the owner's no-wrapping preference. | Agent proposal, pending review |
| 2026-12-10 | **Phase 2 conventions and kit authoring rules accepted** as proposed. | User |
| 2026-12-10 | **Phase 2 conventions:** doc status `Draft → Verified → Confirmed` (+ `Superseded`), with `Stale` computed by the freshness check, never written by hand; claim confidence shown inline (citation = observed, `(inferred)`, `(confirmed: name, date)`); recovered ADRs use `Inferred → Confirmed`; frontmatter field `plan-item` replaces `roadmap-item`; id prefixes `ADR- PROBE- CAP- UX- ASMT- SR- DOC-`, per-component ids `DOC-<component>-<doc>`; Reader and Covers go in each doc's meta table, not frontmatter; freshness compared against the default branch; assessment results `meets / partly / doesn't / n/a / not checked` and severity `high / medium / low`; probes never touch production or shared datastores without the owner's permission; docs-repo access no wider than the code's. | Agent proposal, pending review |
| 2026-12-10 | **Kit authoring rules:** files carried into docs repos never link to kit-only files (`CONVERSION-TRACKER.md`, `UPSTREAM.md`); files that don't exist yet are named as plain paths, not links, until they land; the spine stays `Proposed` until the worked example (Q7) tests it; the new anti-patterns are recorded as anticipated, not observed. | Agent proposal, pending review |
| 2026-12-10 | **Phase 1 layout accepted** as proposed (six decisions in §4.3). | User |
| 2026-12-10 | **Phase 1 layout:** numbered system-level docs + `components/<name>/` per component; clones in gitignored `repos/<org>/<repo>/`; `reviews/` → `assessments/` (`ASMT-`); kit README → `KIT-README.md` hand-over kept; one inventory doc with per-repo sections; kit-only files not copied into docs repos. Details in §4.3. | Agent proposal, pending review |
| 2026-12-10 | **Q9: doc → code links are web links pinned to a full commit hash**, checked offline against local clones. Effects in §6.6. | User |
| 2026-12-10 | **Q6: fork `baseline-starter` once, with an upstream manifest and a drift report** that flags starter changes without failing the gate. Effects in §6.5. | User |
| 2026-12-10 | **Q4: documentation is the end goal.** No handover to the `baseline-starter` build process; the freshness check is the way docs stay current. Effects in §6.4. | User |
| 2026-12-10 | **Q3: the docs serve all four readers** (engineers, agents, stakeholders, operators) through per-reader reading paths, with each fact in one place. Effects in §6.3. | User |
| 2026-12-10 | **Q2: the kit describes and assesses.** Descriptive docs and assessment reports stay separate. Effects in §6.2. | User |
| 2026-12-10 | **Q1: output docs live in a separate documentation repo**, not inside the target repos. Effects in §6.1. | User |
| 2026-12-10 | Phase 0 is inventory only: no files copied from `baseline-starter` until the shape (Q1–Q4) is decided. | Agent proposal, pending review |

## 9. Progress log

| Date | Phase | What happened | Next |
| ---- | ----- | ------------- | ---- |
| 2026-12-10 | 0 | Reviewed all of `baseline-starter` @ `8b598d5`. Wrote this tracker: dispositions (§3), new materials (§4), anti-patterns (§5), open questions (§6). | Answer Q1–Q4, then Phase 1. |
| 2026-12-10 | 1 | Q1 answered: separate docs repo. Recorded effects (§6.1), added Q9 (code-link form), and made the system map core. | Answer Q2–Q4 and Q9. |
| 2026-12-10 | 1 | Q2 answered: describe and assess. Recorded effects (§6.2), moved the standards docs from optional to required rubrics, and added assessment work to Phase 4. | Answer Q3–Q4 and Q9. |
| 2026-12-10 | 1 | Q3 answered: all four readers. Recorded effects (§6.3): reading paths, a primary reader per doc, and a plain-language summary on assessments. | Answer Q4 and Q9. |
| 2026-12-10 | 1 | Q4 answered: docs are the end goal. Recorded effects (§6.4), made the freshness check core, freed the output tree from matching the starter's. Phase 1 unblocked. | Phase 1: fix the output tree and kit layout, write the kit README skeleton. |
| 2026-12-10 | 1 | Q6 and Q9 answered: fork + drift report; pinned web links checked against local clones. Recorded effects (§6.5, §6.6) and added the manifest, drift script and link-check work to Phases 2 and 5. | Phase 1. |
| 2026-12-10 | 1 | Settled the docs-repo layout (§4.3) with its mapping to the starter and to readers, and wrote the kit `README.md` skeleton with the planned kit layout. Six layout decisions logged as proposals. | Review §4.3, then Phase 2. |
| 2026-12-10 | 2 | Phase 1 layout accepted. Wrote the spine, docs map, `CLAUDE.md`, `CONTRIBUTING.md`, `ORIGIN.md` and `UPSTREAM.md`. Moved the layout tree and the documentation DoD out of this tracker into the docs (single home). Logged the Phase 2 conventions and kit authoring rules as proposals. | Review Phase 2, then Phase 3. |
| 2026-12-10 | 2 | Ran `baseline-starter`'s `check-docs.py` (unmodified) on a scratch copy of the kit: links, tables, heading numbering and frontmatter pass on all 8 files; the only failures are 28 README-tree entries for planned files (expected; logged under Phase 5). | Same as above. |
| 2026-12-10 | 3 | Phase 2 accepted. Wrote the recon guide, inventory template, owner-interview guide and kickoff prompts; added four rows to `UPSTREAM.md`; added `templates/` to the docs-repo layout so template links resolve. Logged Phase 3 decisions as proposals. | Review Phase 3, then Phase 4. |
| 2026-12-10 | 4a | Phase 3 accepted. Split Phase 4 into 4a/4b/4c. Wrote seven templates and the kit-feedback stub; six more `UPSTREAM.md` rows; recorded the gate CONFIG changes needed so far under Phase 5. | Review 4a; choose trial run (Q7) or 4b. |
| 2026-12-10 | 4a | Gate run on a scratch copy (starter's gate, CONFIG patched for the new templates): all 20 files pass links, tables, headings and frontmatter, with 11 permitted project-only links and 16 expected README-tree failures. Injected-defect test found that the permitted-links patterns let three broken links through; an exact list closes it. Recorded the fix for Phase 5 and started §10 (findings for `baseline-starter`). | Same as above. |
| 2026-12-10 | 4b | 4a accepted. Wrote nine area templates and the three ADR docs; twelve more `UPSTREAM.md` rows; linked 33 now-existing template/doc mentions in carried docs; added the new template destinations to the Phase 5 CONFIG list. | Review 4b, then 4c. |
| 2026-12-10 | 4b | Gate run on a scratch copy (exact project-only list from 4a, plus the new template destinations): all 32 files pass links, tables, headings and frontmatter; 13 permitted project-only links, all correct. The README-tree check caught that the kit README listed `docs/adr/` only as a folder; fixed by listing its files. Remaining 7 failures are expected: planned 4c/Phase 5 files and names in layout comments (B1). Three injected broken links in 4b files all failed. | Review 4b, then 4c. |
| 2026-12-10 | 4c | 4b accepted. Wrote the rubrics index, five rubrics (85 items) and the assessment template; seven more `UPSTREAM.md` rows; linked the rubrics from the spine and docs map. Cross-reference check between rubrics found two wrong ids in the engineering rubric (fixed). | Review 4c, then Phase 5. |
| 2026-12-10 | 4c | Gate run on a scratch copy (4b settings plus the assessment destination): all 39 files pass links, tables, headings and frontmatter (12 validated, 11 unique ids; the ADR template's placeholder id is excluded by design); 13 permitted project-only links. Remaining 6 failures are expected: 4 names in layout comments (B1) and 2 Phase 5 files. Three injected broken links all failed. | Review 4c, then Phase 5. |
| 2026-12-10 | 5a | 4c accepted. Ported the gate and self-test (tests written first and seen failing on the starter's gate); fixed B1, B2; added kit-only and outside-the-repo rules; trimmed the README layout to existing files; added `LICENSE`, `.editorconfig`, `.gitignore`. Simulating a fresh docs repo found sibling-repo links (B4); fixed. Gate PASS on the kit and on the simulation; 32 tests OK. | Review 5a, then 5b. |
| 2026-12-10 | 5b | 5a accepted. Added pinned code-link checks, the `repos/` rule, the `..` guard and the freshness report, tests first against real git repos (48 cases OK). End-to-end run on a simulated docs repo with a clone of `baseline-starter`: passes, flags exactly the stale file, fails each bad citation with a usable message. Drafted sourcing-check options A–D for the owner. | Owner picks a sourcing-check option; review 5b; then 5c. |
| 2026-12-10 | 5b | Owner chose sourcing options A + B. Built both tests first (62 cases OK); the new label check found and the kit fixed 5 malformed labels in its own files; end-to-end run on a simulated docs repo showed B listing exactly the unsupported sections and A failing the bad label. Spine §4.2 now describes both checks. | Review 5b, then 5c. |
| 2026-12-10 | 5c | 5b accepted. Built `fetch-repos.py`, the CI workflow, the PR template and the kit-only drift report, tests first. Simulated CI end to end; real drift run against the starter (0 of 41 sources changed). Phase 5 complete. | Review 5c; choose the Q7 repo for Phase 6. |
| 2026-12-10 | 6 | Q7 answered: Budgeteer. Created `Docs/budgeteer-docs` from the kit; ran recon (`BGT-R01`) by the recon guide. Gate PASS on the trial repo (97 code citations verified); Budgeteer untouched. Trial kit feedback K1–K7; option-C evidence recorded. | Review; owner interview or fold K1 back first. |
| 2026-12-10 | 6 | Owner interview `BGT-R02` run in conversation, three themes; answers recorded in the trial repo as `(confirmed: the owner, 2026-12-10)`. Verify-and-link adopted for Budgeteer's own docs. | `BGT-A01`, or fold K1 back first. |
| 2026-12-10 | 6 | Folded K1 into the kit: spine §4.3, §4.8, §5.3, §7, §11; recon guide; inventory, interview-guide and plan templates; `ORIGIN.md`; kit-feedback stub. Kit gate PASS, self-test OK; copied the changed carried files into the trial repo; trial gate PASS (102 citations). | Review K1; then `BGT-A01` or K2–K7. |
| 2026-12-10 | 6 | `BGT-A01` done in the trial: getting started verified by running it; Node 24 test failures isolated to the Node version; front page added; K8–K10 logged. | Review; `BGT-A04` or fold K2–K10. |
| 2026-12-10 | 6 | `BGT-A04` done in the trial: sign-in and household scoping, PROBE-02 on cross-household ledger access. 208 citations, gate PASS. | Review; `BGT-A05` or fold K2–K10. |
| 2026-12-10 | 6 | `BGT-A05` done in the trial: backup and restore, PROBE-03 on both reset paths. 263 citations, gate PASS. | Review; `BGT-A06` or fold K2–K10. |
| 2026-12-10 | 6 | `BGT-A06` done in the trial: money and allocation, PROBE-04 on transfer-leg allocations. 348 citations, gate PASS. | Review; `BGT-A07` or fold K2–K10. |
| 2026-12-10 | 6 | Owner answered `BGT-A06`'s four questions: allocations on transfer legs are **intended** (a candidate finding withdrawn); ADR-0003 and the glossary acknowledged as out of date; the split rule documented precisely (capability §5.1). Kit evidence: recording the transfer-leg behaviour as a question instead of a bug was right. | `BGT-A07` or fold K2–K10. |
| 2026-12-10 | 6 | `BGT-A07` done in the trial: deploy contract, PROBE-05 static compose checks (19/19). 412 citations, gate PASS. | Review; `BGT-A08` or fold K2–K10. |
| 2026-12-10 | 6 | `BGT-A08` done in the trial: accounts and reconciliation, PROBE-06 on archived accounts. 468 citations, gate PASS. | Review; `BGT-A09` or fold K2–K10. |
| 2026-12-10 | 6 | `BGT-A09` done in the trial: recurring and templates, PROBE-07. 533 citations, gate PASS. | Review; `BGT-A10` or fold K2–K10. |
| 2026-12-10 | 6 | `BGT-A10` split into A10/A12/A13/A14; A10 (budget tracking) done, PROBE-08. 592 citations, gate PASS. | Review the split; `BGT-A12` or fold K2–K12. |
| 2026-12-10 | 6 | Split approved. `BGT-A12` done in the trial: forecast and pay periods, PROBE-09. 660 citations, gate PASS. | Review; `BGT-A13` or fold K2–K12. |
| 2026-12-11 | 6 | `BGT-A13` done in the trial: debts and net worth, PROBE-10. 726 citations, gate PASS. | Review; `BGT-A14` or fold K2–K12. |
| 2026-12-11 | 6 | `BGT-A14` split into A14/A15/A16; A14 (screen map + part 1) done, PROBE-11 in the browser. 787 citations, gate PASS. | Review the split; `BGT-A15` or fold K2–K13. |
| 2026-12-11 | 6 | Screen-inventory split approved. `BGT-A15` done in the trial: part 2, PROBE-12 in the browser. 831 citations, gate PASS. | Review; `BGT-A16` or fold K2–K13. |
| 2026-12-11 | 6 | `BGT-A16` done in the trial: screen inventory complete, PROBE-13 in the browser. 849 citations, gate PASS. | Review; `BGT-A11` or fold K2–K13. |
| 2026-12-11 | 6 | `BGT-A11` split into A11/A17; A11 (architecture, domain model) done, PROBE-14. 916 citations, gate PASS. | Review the split; `BGT-A17` or fold K2–K14. |
| 2026-12-11 | 6 | Split approved. `BGT-A17` done: product overview, operations, PROBE-15; deploy contract corrected. All documentation items done. 953 citations, gate PASS. | Review; `BGT-X01` (assessment) or fold K2–K15. |
| 2026-12-11 | 6 | `BGT-X01`: assessment split X01/X02/X03; X01 (architecture, testing) done, PROBE-16. 972 citations, gate PASS. | Review the split and fact-check; `BGT-X02` or fold K2–K16. |
| 2026-12-11 | 6 | Assessment split approved. `BGT-X02` (engineering) done; architecture and operations corrected (request ids). 986 citations, gate PASS. | Fact-checks; `BGT-X03` or fold K2–K17. |
| 2026-12-11 | 6 | `BGT-X03` (security, deployment) done, PROBE-17; **trial plan complete**. 1,000 citations, gate PASS. | Owner fact-checks the three reports; then fold K2–K18 into the kit. |
| 2026-12-11 | 6 | Fold-back grouping approved. **Group 1 (verification rigour) folded**: deploy-contract template (K15), probe template (K10, K11, time limit, probe the gather), spine §5.3/§6/§9/§11, status-report template, `ORIGIN.md` (first seen failure mode). Kit gate PASS, self-tests OK. | Review; then Group 2 (recon and existing docs). |
| 2026-12-11 | 6 | **Group 2 (recon and existing docs) folded**: checker K3 (tests first, 69 tests), recon guide (K2, K4, K6), inventory, `CLAUDE.md` (K7), getting-started (K9), architecture and domain-model templates (K14). Kit gate PASS, self-tests OK. | Review; then Group 3 (planning and session mechanics). |
| 2026-12-11 | 6 | **Group 3 (planning and session mechanics) folded**: plan template (K5, K12), README template and docs map (K8, reading paths), screen-inventory template (K13), spine §10 (working notes), status-report template (cross-area patterns). Kit gate PASS, self-tests OK. | Review; then Group 4 (assessment and rubrics), the last. |
| 2026-12-11 | 6 | **Group 4 (assessment and rubrics) folded**: checker owner-only rule (tests first, 75 tests; validated on the trial), six rubric items, assessment template, spine §4.4 and §9. **K1–K18 all folded; the kit fold-back is complete.** | Review; then the trial's open threads (the owner's fact-check of the three reports), and whatever the owner picks next for the kit. |
| 2026-12-11 | — | **Diagram guide added** (Mermaid first, Excalidraw by exception): `templates/DIAGRAM-GUIDE.md`, pointers from the system-map, architecture and domain-model templates (their ASCII placeholders now Mermaid), spine §4.3, docs map (`diagrams/` folder), README tree, gate config (guide read in place, frontmatter-exempt). Gate PASS. | Review. |

## 10. Findings to send back to `baseline-starter`

Things found while building this kit that affect `baseline-starter` itself (§6.5). Kept here until they're raised upstream, e.g. as rows in the starter's `docs/KIT_FEEDBACK.md`.

| # | Finding | Evidence | Suggested fix | Raised upstream? |
| - | ------- | -------- | ------------- | ---------------- |
| B1 | The README-tree check matches **any** filename in the tree block, including names mentioned only in comments (e.g. `# becomes KIT-README.md`), and reports them as missing. | Starter `check-docs.py` @ `8b598d5`, run on a scratch copy of this kit after Phase 2. | Ignore text after `#` on each tree line before extracting names. | no (fixed in this kit, 5a) |
| B2 | `PROJECT_ONLY_TARGETS` permits **any** `docs/0N_NAME.md` and **anything inside** the per-project folders, so a typo'd numbered doc name or a template link with the wrong `../` depth into one of those folders is listed as permitted, not failed. That's an Unasked-Question Gate in the docs gate itself. | Three injected defects permitted by the starter's patterns on a scratch copy after Phase 4a; all three failed once the list was exact. | Make the numbered docs an exact list, and allow the per-project folders only as folder links, not their contents. | no (fixed in this kit, 5a) |
| B3 | `.editorconfig` sets a 2-space default indent, but the starter's own Python scripts use 4 spaces, so an editor following it mis-indents them. | Starter `.editorconfig` and `scripts/check-docs.py` @ `8b598d5`. | Add a `[*.py]` section with `indent_size = 4`. | no |
| B4 | A relative link that resolves **outside** the repo passes whenever the target happens to exist on that machine (e.g. a sibling checkout), and fails everywhere else. | Found in this kit by simulating a fresh docs repo; the starter's gate has the same logic. | Fail any link that resolves outside the repo root, regardless of whether it exists. | no |

