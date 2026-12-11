---
id:     DOC-INVENTORY  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:   inventory
status: Draft  # Draft → Verified → Confirmed
---
<!--
INVENTORY TEMPLATE — copy to docs/02_INVENTORY.md. The output of recon (templates/RECON-GUIDE.md): what each repo in scope contains, as observed, plus the coverage map that says what was and wasn't read. Descriptive only: no judgements (candidate findings go in the recon status report). Every finding is cited with a link pinned to the surveyed commit, or labelled (inferred).

One section per repo under §2. Split into a docs/inventory/ folder only if it outgrows one file. Delete guidance text as you fill it in; keep the headings.
-->

# Inventory — <System>

| Field        | Value |
| ------------ | ----- |
| Status       | Draft · Verified · Confirmed |
| Owner        | <who maintains this docs repo> |
| Reader       | Agents and engineers; the coverage map (§4) is for everyone |
| Covers       | <the repos in §1> · Doesn't cover: <repos deliberately out of scope> |
| Recon        | <YYYY-MM-DD>, time-box <stated box> |
| Last updated | <YYYY-MM-DD> |

**Resume here:** one paragraph a cold reader can start from: what the system is (inferred), how many repos and components, how much was read, and the single riskiest misunderstanding to settle next.

---

## 1. Scope

| Repo | URL | Default branch | Surveyed commit (full hash) | Owner | In scope? |
| ---- | --- | -------------- | --------------------------- | ----- | --------- |
| <org/repo> | <https://…> | <main> | <40-char hash> | <name or team> | yes |
| <org/other> | <https://…> | — | — | <name> | no: <why> |

## 2. Repos

Copy this subsection once per repo in scope.

### <org/repo>

**Purpose** (inferred unless confirmed): one or two sentences.

**Components** (each gets a `docs/components/<name>/` folder):

| Component | Path | Kind | Notes |
| --------- | ---- | ---- | ----- |
| <name> | <path in repo, linked> | <service · web app · library · CLI · job · worker> | … |

**Observed stack**, cited to manifests:

| Layer | What | Evidence |
| ----- | ---- | -------- |
| Language / runtime | … | <pinned link to manifest> |
| Framework(s) | … | … |
| Datastore(s) | … | … |
| Build / package tooling | … | … |

**Entry points:** where execution starts (server startup, route registration, CLI, jobs, workers, consumers), each linked.

**Commands as found, not run.** The getting-started probe verifies these.

| Purpose | Command | Found in |
| ------- | ------- | -------- |
| Install | … | <link> |
| Run | … | … |
| Test | … | … |
| Build | … | … |

**Configuration:** environment variable and config key **names** (never values), config files, feature flags, and where secrets are expected to come from (secret store, env var, mounted file).

**Data:** datastores, where the schema is defined (migrations, ORM models, schema files), seeds and fixtures (shapes only).

**Interfaces:** *exposed* (routes, API schemas, CLI, events, public library API) and *consumed* (other repos, third parties, shared databases), each linked.

**CI and deploy:** pipelines and what they gate on, images built, infrastructure-as-code, named environments.

**Tests:** kinds, locations, rough count, which parts of the code they touch.

**Existing docs and how far to trust them:**

Size it up first: how many docs of which kinds, and how recently they changed relative to the code.

| Doc | What it claims (summary) | Spot-checked claims | Trust | Proposed strategy |
| --- | ------------------------ | ------------------- | ----- | ----------------- |
| <README.md, linked> | … | <2–3 claims, each ✅ matched / ❌ contradicted, linked> | high · medium · low · unknown | adopt · supersede · ignore |

The strategies are proposals until the owner says which docs they maintain ([`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md) §4.8); add that as an open question in §7.

**History signals:** age, last activity, hot spots (most-changed paths), large rewrites, code that looks abandoned. About areas, not people.

## 3. Cross-repo connections

How the repos in scope fit together, as far as recon could see. This feeds the system map.

| From | To | How | Evidence |
| ---- | -- | --- | -------- |
| <component> | <component or third party> | <HTTP call · shared DB · library · event · deploy order> | <link> |

## 4. Coverage map

What recon read, measured against what exists ([`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md) §4.7). Directories come from git's list of tracked files. The **Documented in** column is filled in as areas are documented, so this map stays the record of what the docs do and don't cover.

### <org/repo>: <N> tracked files, <M> read or searched

| Path | Files | Recon | Why not read | Documented in | At commit |
| ---- | ----- | ----- | ------------ | ------------- | --------- |
| <dir/> | <n> | read · searched · listed · not read | <out of scope · generated · vendored · time-box> | <doc link, or —> | <short hash, or —> |

## 5. Riskiest misunderstandings

What a reader is most likely to get wrong, most damaging first. This orders the documentation plan ([`../templates/RECON-GUIDE.md`](../templates/RECON-GUIDE.md) §6).

| # | Misunderstanding or unknown | Why it's risky for a reader | How to settle it | Area |
| - | --------------------------- | --------------------------- | ---------------- | ---- |
| 1 | … | … | read further · probe · ask the owner | <plan area> |

## 6. Sensitive material found

Location only, **never values** ([`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md) §8). Say first **how you looked** (the recon guide's §4.13: names, shapes, history) and what that doesn't cover. If nothing was found, keep that sentence and say so; a bare "none found" doesn't say how hard anyone looked.

| What | Where (path + commit) | Raised with | Date |
| ---- | --------------------- | ----------- | ---- |
| <committed secret · real-looking personal data in fixtures · …> | <path @ short hash> | <human / owner> | <YYYY-MM-DD> |

## 7. Open questions and contradictions

Specific, cited questions for the owner interview. Contradictions list **both** sides; don't pick one.

| # | Question | Evidence | For | Status |
| - | -------- | -------- | --- | ------ |
| Q1 | … | <links: what the doc says vs. what the code does> | <owner> | open |

## 8. Outputs and next steps

- [ ] **System map skeleton** written (`01_SYSTEM_MAP.md`) from §2 components and §3 connections.
- [ ] **Documentation plan** drafted (`03_DOC_PLAN.md`): getting-started for each component first, then the areas behind §5, then the rest.
- [ ] **Owner interview** scheduled for the questions in §7.
- [ ] **Candidate findings** parked in the recon status report for the assessment.
