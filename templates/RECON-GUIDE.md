<!--
RECON GUIDE — carry as-is. The agent's playbook for surveying the repos in scope BEFORE any doc about the system is written. Read, not filled in. Its output is captured in docs/02_INVENTORY.md (from INVENTORY-TEMPLATE.md). See docs/00_WAYS_OF_WORKING.md §3 and §7.
-->

# Recon Guide — surveying the repos

| Field   | Value |
| ------- | ----- |
| Status  | Proposed |
| Owner   | DrewskiLabs |
| Reader  | Agents (and people) starting on a new system |
| Purpose | How the agent turns "here are some repos" into an inventory, a coverage map and a documentation plan. |

Recon is the **front door** of the kit. Before any area is documented, the agent surveys every repo in scope: what's there, how it fits together, what the existing docs claim, and where a reader is most likely to be misled. The output goes in `docs/02_INVENTORY.md` (from [`INVENTORY-TEMPLATE.md`](INVENTORY-TEMPLATE.md)). It also seeds the system map, the documentation plan and the first owner interview.

This guide is **carried as-is** and **read, not filled in**.

> **Why this comes first.** *The code is the reality* ([`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §2). Recon is the first honest look at that reality, broad and shallow, so the documentation plan is ordered by what's actually there rather than by what the README says is there.

---

## 1. How to run it

- **Read only.** Recon reads files and runs commands that change nothing: listing files, reading git history, listing dependencies. **It doesn't build, run or test anything.** Running the system is the getting-started probe, the first documented area ([`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §7).
- **Breadth before depth.** Touch every top-level part of every repo before going deep anywhere. A rabbit hole in one service leaves the rest unsurveyed and the coverage map dishonest.
- **Capture as you go**, into the inventory, with citations. A finding you can't cite is labelled `(inferred)`.
- **Time-box it.** State the box before you start: a few hours for a small repo, about a day for a large one. If the box runs out, the coverage map says what wasn't reached. That's a valid result.
- **Recon is one block.** It ends with a status report and a stop for review, like any other block. For many or large repos, the plan may split recon into one block per repo.

## 2. Before you start

- [ ] **Clones are in place** under `repos/<org>/<repo>/` (gitignored). Cloning private repos needs the human's credentials: ask, don't improvise access.
- [ ] **Each clone is at a known commit.** Fetch the default branch and record its **full** commit hash. Every citation in recon pins to that commit.
- [ ] **Scope is written down**: which repos are in, and which related repos are deliberately out.
- [ ] **The time-box is stated.**

## 3. Operating principles

1. **Cite everything.** Recon findings use the same pinned links as every other doc ([`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §4.3).
2. **Existing docs are claims, not facts.** Record what they say, then spot-check it against the code (§4.10).
3. **Say what you skip.** Every directory is marked *read*, *searched*, *listed* or *not read* in the coverage map (§5).
4. **Don't open secrets.** If a file looks like it holds credentials (`.env`, key files, a config with values filled in), record its path and stop reading it. If a secret is **committed**, record that it exists and where, never its value, and **tell the human now** ([`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §8).
5. **Don't judge yet.** Recon is descriptive. Things that look wrong go in the status report as candidate findings for the assessment, not into the inventory as opinions.
6. **Hunt for the riskiest misunderstanding.** The single most valuable output is a short list of things a reader is most likely to get wrong (§6).

## 4. The survey ladder

Work through these themes for each repo, roughly in order. Each maps to a section of the inventory.

### 4.1 Shape → *inventory: components*
- The top-level tree. Is it one deployable, a library, or a monorepo with several?
- Rough size: file counts by language, by top-level directory.
- Which **components** it contains (each becomes a `docs/components/<name>/` folder).
- **Bundled process material.** A repo can carry a starter kit or process scaffolding (templates, examples, kickoff prompts) that looks like system docs. List it, mark it out of scope in the coverage map, and confirm that with the owner, so it isn't adopted or documented by mistake.

### 4.2 Manifests and stack → *inventory: observed stack*
- Dependency manifests and lockfiles, runtime versions, container files, build tool config.
- Record the stack as **observed**, citing the manifest. This replaces the starter's stack ADR: here the stack is found, not chosen.

### 4.3 Entry points → *inventory: entry points*
- Where execution starts: `main` functions, server startup, route registration, CLI commands, scheduled jobs, workers, event consumers, serverless handlers.
- These are the anchors the area docs will hang off.

### 4.4 Build, run and test as declared → *inventory: commands as found*
- Scripts, Makefiles, task runners, CI steps. Record the commands **as found, not run**, and label them so. The getting-started probe verifies them.

### 4.5 Configuration and environment → *inventory: config*
- **Names** of environment variables and config keys (search for where the code reads them), config files, feature flags.
- **Where** secrets are expected to come from: a secret store, an env var, a mounted file. Never their values.

### 4.6 Data → *inventory: data*
- Datastores used, migration history, ORM models or schema files, seeds and fixtures.
- Record **shapes, not contents**. A fixture full of realistic-looking personal data is a security note, not something to quote.

### 4.7 Interfaces → *inventory: interfaces*
- **Exposed:** HTTP routes, API schemas (OpenAPI, GraphQL, protobuf), CLI surface, published events, a library's public API.
- **Consumed:** other repos in scope, third-party APIs and SDKs, shared databases.

### 4.8 CI/CD and deployment → *inventory: CI and deploy*
- Pipelines, what they run and gate on, images built, infrastructure-as-code, named environments.

### 4.9 Tests → *inventory: tests*
- Kinds of tests (unit, integration, end-to-end), where they live, a rough count, and which parts of the code they touch. Whether they pass is for the getting-started probe.

### 4.10 Existing docs → *inventory: existing docs and trust*
- READMEs, `docs/` folders, ADRs, wiki links, substantial code comments.
- **Size it up first.** How many docs, of which kinds (ADRs, specs, runbooks, status logs), and how recently they changed relative to the code. A repo with a large, recently updated doc set changes the whole plan ([`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §4.8).
- **Spot-check two or three concrete claims per doc** against the code and rate its trust: *high* (claims matched), *medium* (some drift), *low* (contradicted), *unknown* (not checked). Contradictions go to *Open questions*, with both sides cited.
- **Propose an existing-docs strategy** for each doc or doc family: *adopt* (verify and link), *supersede* (write fresh, mark the old one historical) or *ignore* (out of scope, e.g. bundled process material). It's a proposal: which docs are maintained is the owner's call, so it becomes an interview question.

### 4.11 History → *inventory: history signals*
- Age, last activity, most-changed paths (hot spots), large rewrites, code that looks abandoned.
- Use history to find **areas**, not to judge **people**. Don't profile individual contributors; name owners only where the inventory needs a contact.

### 4.12 Connections → *inventory: cross-repo connections*
- How this repo talks to the others in scope: calls, shared data, shared libraries, deploy ordering. This feeds the system map.

### 4.13 Sensitive material → *inventory: sensitive material found*
Look mechanically, without opening anything sensitive:
- **Names.** List tracked files whose names suggest secrets or data: env files, keys and certificates, credentials, dumps, exports, spreadsheets.
- **Shapes.** In data-like files, **count, never print**, lines that look like money, dates or identifiers.
- **History.** Search every added line in `git log --all -p` for credential patterns (private-key headers, cloud and API tokens, URLs with passwords, long secret assignments). Print only the pattern, path and commit. Classify each match with its value **masked**: its length, its shape (letters as `a`, digits as `9`) and the surrounding text are enough to tell a placeholder from a secret.
- **Say what this isn't:** a pattern search, not a dedicated secret scanner. A scanner is stronger, and installing one is a download that needs the owner's permission.

## 5. Coverage as you go

Coverage is measured, not remembered ([`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §4.7):

- **Enumerate what exists** from git's own list of tracked files, grouped by top-level directory, so generated and ignored files don't skew it.
- **Mark each directory** in the coverage map as *read* (files opened and read), *searched* (patterns or counts only), *listed* (names only) or *not read*, with a reason for anything not read (out of scope, generated, vendored, time-box ran out).
- **Totals per repo:** files tracked versus files read or searched. A low number is fine; an unstated one isn't.

## 6. Finding the riskiest misunderstandings

These shape the order of the documentation plan. Signals to look for:

- **Docs that contradict the code**, especially on setup, auth or data handling.
- **Names that lie**: a function, flag or table whose name says one thing while its code does another.
- **Behaviour that depends on something the source doesn't show**: runtime config, feature flags, generated code, dependency injection, data in the database.
- **Code that looks live but isn't** (or looks dead but runs): unused routes, abandoned modules, a second implementation of the same thing.
- **High-stakes areas**: authentication and authorization, money, data ownership and deletion, deployment and recovery.
- **Hot spots with no tests**: paths changed often and covered by nothing.

For each, record why it's risky for a reader and how it could be settled: by more reading, by a probe, or by asking the owner.

## 7. Exit criteria

Stop and write up when **all** of these hold:

- [ ] Every repo in scope has an inventory section, with every finding cited or labelled `(inferred)`.
- [ ] The **coverage map** is filled in for every repo, with totals.
- [ ] **Components** are named, each with its repo and path.
- [ ] **Cross-repo connections** are listed, as far as recon could see.
- [ ] **Existing docs** are listed with a trust rating, the claims spot-checked, and a proposed strategy (adopt / supersede / ignore).
- [ ] The **riskiest misunderstandings** are listed, each with how it could be settled.
- [ ] **Open questions** for the owner are written as specific, cited questions.
- [ ] The **sensitive-material search** (§4.13) is done and recorded, including what it doesn't cover.
- [ ] Any committed secret has been **reported to the human**.

You don't need answers to everything. Recon ends when you know **what to document first and what to ask**, not when you understand the whole system.

## 8. What recon feeds

1. **The system map** (`docs/01_SYSTEM_MAP.md`, from [`SYSTEM-MAP-TEMPLATE.md`](SYSTEM-MAP-TEMPLATE.md)): a skeleton of repos, components, owners, documented commits and connections.
2. **The documentation plan** (`docs/03_DOC_PLAN.md`, from [`DOC-PLAN-TEMPLATE.md`](DOC-PLAN-TEMPLATE.md)): getting-started for each component first, then the riskiest areas, then the rest ([`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §7). If the target repo has substantial docs of its own, the owner interview goes before the first area, because it sets each area's existing-docs strategy.
3. **The first owner interview**, using the open questions, run with [`OWNER-INTERVIEW-GUIDE.md`](OWNER-INTERVIEW-GUIDE.md).
4. **Candidate findings** for the eventual assessment, parked in the recon status report.

## 9. Anti-patterns

- **Writing area docs during recon.** Recon produces an inventory and a plan; the area docs come after, one per session.
- **Going deep too early.** Understanding one service perfectly while three are untouched.
- **Trusting the README.** Recording existing docs as fact instead of as claims to check (*README Laundering*).
- **Running things.** Builds, migrations, test suites and scripts can change state; they belong to the getting-started probe, in a throwaway environment.
- **Reading secrets.** Opening a credentials file "just to see the shape".
- **Skipping silently.** Leaving a directory out of the coverage map because it was dull (*Silent Coverage Gap*).
