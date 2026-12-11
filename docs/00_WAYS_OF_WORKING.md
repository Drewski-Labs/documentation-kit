---
id:     DOC-WAYS-OF-WORKING
type:   standard
status: Proposed
---
# 00 — Ways of Working

| Field   | Value |
| ------- | ----- |
| Status  | Proposed: not yet tested against a real system (the worked example will validate it) |
| Owner   | DrewskiLabs |
| Reader  | Agents and people documenting a system with this kit |
| Purpose | The process spine for every docs repo built with this kit. |

This document is **stack-agnostic** and **system-agnostic**. It says *how* we document existing software, not what any particular system is. If a plan for a docs repo conflicts with this document, **stop and reconcile it here first**. Don't diverge silently.

---

## 1. Why this exists

The kit's sibling, `baseline-starter`, exists because a project once reached a polished, fully tested state and was still scrapped: rigour and "Accepted" labels had been mistaken for correctness. Documentation has the same trap. **Docs can read as authoritative while describing a system that isn't the one in the repo.** A reader who trusts them acts on fiction, and the more polished the docs, the less anyone checks.

The failure modes this kit is built to prevent are named in §11. In short: rationale nobody gave, READMEs repeated as fact, coverage gaps nobody mentions, snapshots with no date, bugs written up as features, secrets copied into docs, and maintained docs rewritten into a second, drifting copy. Unlike the starter's lessons, **these are anticipated, not yet observed** in a project run with this kit. They are recorded in [`ORIGIN.md`](../ORIGIN.md) and will be confirmed or revised through [`docs/KIT_FEEDBACK.md`](KIT_FEEDBACK.md).

---

## 2. Core principles

1. **The code is the reality.** Every claim about behaviour is traced to the code (a pinned link), to running it (a probe), or to a named person. Never write from a README, a comment or memory alone.
2. **Inferred ≠ observed ≠ confirmed.** Say how you know each thing (§4.2). Reading a function name is not the same as watching it run, and neither tells you it was intended.
3. **Never invent the "why".** Code shows what and how. Why is almost never in the code. Without a source it is labelled *inferred*, or it becomes a question for the owner.
4. **Document one area end to end.** A capability or subsystem across domain → data → interfaces → UI → deploy, not "all the data models, then all the APIs" (§5).
5. **Front-load the risky areas.** Document first what is most misunderstood or most expensive to get wrong (§7).
6. **Usable at every step.** After each area: could a new engineer, an agent, a stakeholder or an operator act on this today?
7. **Say what you didn't read.** Coverage is stated, never implied (§4.7).
8. **Describe and assess separately.** Descriptive docs say what is. Judgements go only in assessment reports (§9).
9. **Never copy a secret or real data, and change nothing.** Refer to where sensitive things live; never quote them. Probes are read-only against anything shared (§6, §8).

---

## 3. The lifecycle: Recon → Draft → Verify → Confirm, then Assess

```
            ┌─────────┐   ┌─────────┐   ┌──────────┐   ┌──────────┐
  repos  →  │  RECON  │ → │  DRAFT  │ → │  VERIFY  │ → │ CONFIRM  │ → documented area
            │(survey) │   │ (write) │   │(check it)│   │ (owner)  │
            └─────────┘   └─────────┘   └──────────┘   └──────────┘
                                                              ↓
                                                  ASSESS (separately, §9)
```

1. **Recon**: once per system, refreshed when repos are added. A survey of every repo before anything is written, following [`templates/RECON-GUIDE.md`](../templates/RECON-GUIDE.md). Output: the system map skeleton (`01`), the inventory with its coverage map (`02`), and the documentation plan (`03`).
2. **Draft**: per area. Write from the code, citing as you go. Anything not checked is labelled *inferred*.
3. **Verify**: check each claim against the code, run every command the doc tells a reader to run, and probe where reading isn't enough (§6). Claims move from *inferred* to *observed*, or get corrected.
4. **Confirm**: the owner reviews the area and answers its open questions (guided by [`templates/OWNER-INTERVIEW-GUIDE.md`](../templates/OWNER-INTERVIEW-GUIDE.md)). Intent and rationale become *confirmed*, or stay *inferred* and are labelled so.
5. **Assess**: separately, once the areas being scored are documented, because findings cite the descriptive docs as evidence (§9).

Small systems can compress steps (§12), but nothing reaches a reader as observed fact without being checked against the code.

---

## 4. Status, confidence, provenance

### 4.1 Document status

Every doc carries a `status` in its frontmatter. Statuses describe the **document**. How much you can trust a single claim inside it is §4.2.

| Status | Meaning |
| ------ | ------- |
| `Draft` | Being written. Claims may be unverified. Not for readers yet. |
| `Verified` | Every behavioural claim is cited or labelled *inferred*; every command in it was run; the documentation Definition of Done (§5.3) holds. |
| `Confirmed` | Verified, **and** the owner has reviewed it. Open questions are answered or still listed. Rationale is confirmed or still labelled *inferred*. |
| `Superseded` | Replaced by another doc (ADRs and other append-only records: supersede, don't edit). |

**Stale is not a status anyone writes.** It is computed by the freshness check (§4.6) and shown on the front page. A `Confirmed` doc whose cited code has since changed is still `Confirmed` for the commit it cites, and stale for today.

**Which statuses each artifact uses:**

| Artifact | States |
| -------- | ------ |
| Descriptive docs: system map, inventory, product overview, architecture, domain model, operations, per-component docs, capabilities, screen inventories | `Draft → Verified → Confirmed` |
| Recovered ADRs | `Inferred` (decision observed, rationale reconstructed) → `Confirmed` (owner confirmed the rationale) → `Superseded` |
| Accepted deviations (ADRs from assessment findings) | `Confirmed` from the start: the owner is the source |
| Probes | `Open → Done` |
| Assessments, status reports | `Snapshot`: frozen when they land |
| Documentation plan / its history | `Living` / `Append-only` |
| Kit standards: this spine, the rubrics | `Proposed → Accepted` |

### 4.2 Claim confidence

Within a doc, every claim about the system's behaviour carries its basis:

| Confidence | How it's shown | What it rests on |
| ---------- | -------------- | ---------------- |
| **Observed** | A citation right after the claim: a pinned code link, a probe report, a test. No label needed; the citation *is* the label. | Checked against the code, or by running it. |
| **Inferred** | `(inferred)` | Names, comments, structure, a README, a commit message, a guess at intent. Not checked against behaviour. |
| **Confirmed** | `(confirmed: <name>, <YYYY-MM-DD>)` | An owner said so. Used for intent and rationale. |

Rules:

- **An uncited, unlabelled claim about behaviour is a defect**, the same as a broken link. The docs gate can't tell a behavioural claim from any other sentence, so it checks two proxies: it **fails** a malformed label (anything that looks like a label but isn't exactly `(inferred)` or `(confirmed: <name>, <YYYY-MM-DD>)` with a real date), and it **reports** every `##` section of a descriptive doc that has no code citation, probe link or label. The report never fails the gate; read it before marking a doc `Verified`.
- **Every "why" without a source is `(inferred)`.** No exceptions for "obvious" reasons.
- **Contradictions are listed, not resolved by choosing one side.** When the README says one thing and the code does another, or a comment disagrees with behaviour, record both in the doc's *Open questions* section with citations. The owner decides which is intended.
- Existing docs in the target repo are **evidence of intent, not of behaviour**. Cite them, but a README claim about what the code does stays *inferred* until checked against the code. How existing docs are used area by area is §4.8.

Example (raw markdown, so the format is visible):

```markdown
Sessions expire after 30 minutes of inactivity ([session timeout](https://git.example.com/acme/api/blob/0123456789abcdef0123456789abcdef01234567/src/auth/session.ts#L40-L52)). The short timeout was chosen for a compliance requirement (confirmed: J. Owner, 2026-12-14). Refresh tokens appear unused by the web client (inferred).
```

### 4.3 Citing sources

- **Code:** a web link pinned to a **full 40-character commit hash**, with a line range where it helps: `https://<host>/<org>/<repo>/blob/<sha>/<path>#L10-L20`. The link text says *what* is there, not the path. Branch links (`/blob/main/…`) and short hashes are not citations: they change meaning as the code moves, and the gate rejects them.
- **Running it:** link the probe report (or status report) where the command was run and its output recorded.
- **People:** the `(confirmed: …)` label. Record the owner interview itself in the area's status report.
- **Diagrams:** a diagram is a set of claims, so it carries an evidence table directly below it, one cited row per edge; citations never go inside the diagram itself. Mermaid by default, Excalidraw by exception ([`templates/DIAGRAM-GUIDE.md`](../templates/DIAGRAM-GUIDE.md)).
- **History:** PRs, issues and commits are linked directly (they're pinned by nature). A commit message is evidence of intent at the time, so it supports *inferred* rationale, not *confirmed*.
- **The target repo's own design docs:** an ADR or design doc written by the system's owners is a **written source for rationale and intent**. Cite it with a pinned link and the rationale counts as sourced. It never stands in for behaviour: what the code does is still cited to the code or a probe (§4.8).

The docs gate verifies code citations offline: each `<host>/<org>/<repo>` maps to a local clone under `repos/<org>/<repo>/`, and the gate checks that the commit, file and lines exist there.

### 4.4 Frontmatter and ids

Every doc under `docs/` carries a small YAML frontmatter block, and every template that produces one ships it pre-filled, so a doc copied from a template starts out valid:

```yaml
---
id: <PREFIX-slug>        # stable + typed, see the table below
type: <doc-type>         # system-map · capability · probe · assessment · adr · …
status: <status>         # §4.1
plan-item: <id>          # the documentation-plan item this belongs to (optional)
supersedes: <id>         # append-only records only
access: owner-only       # optional: keeps a doc off the front page and docs map (§9)
---
```

**Every `id` is typed by its prefix, unique across the docs repo, and stable for the life of the doc.** The id, not the filename, is the identity.

| Prefix | For | Example |
| ------ | --- | ------- |
| `ADR-` | recovered decisions and accepted deviations | `ADR-0004` |
| `PROBE-` | probe reports | `PROBE-07` |
| `CAP-` | capability docs | `CAP-invoice-export` |
| `UX-` | screen/flow inventories | `UX-admin-console` |
| `ASMT-` | assessment reports | `ASMT-2026-12-20-security` |
| `SR-` | status reports | `SR-2026-12-15-auth` |
| `DOC-` | everything else: system map, inventory, plan, product overview, architecture, domain model, operations, per-component docs, rubrics, indexes | `DOC-SYSTEM-MAP`, `DOC-billing-api-interfaces` |

Per-component docs include the component in the id (`DOC-<component>-<doc>`) so ids stay unique across `components/`.

Keep frontmatter to what a gate check needs. Everything for human readers goes in the **meta table** at the top of each doc, which always includes **Reader** (the primary reader; see the reading paths in the [docs map](README.md)) and **Covers** (what the doc covers and what it deliberately doesn't, §4.7).

**When a gate starts enforcing a convention, the templates change in the same change.** Otherwise the person who followed the template correctly is the one who gets the red gate.

### 4.5 Link policy

- **Doc → doc: strict everywhere.** Every target must exist, append-only records included.
- **Doc → code: pinned links only, strict everywhere.** A pinned link never breaks when the code moves, so the starter's exception for dated records isn't needed. Relative paths into `repos/` are not allowed: they point at whatever the clone has checked out today.
- **Fenced code blocks are skipped** (sample text, not references). A trailing `:NN` on a doc path is a line reference and is stripped before resolving.
- **A template's links are resolved from where it is copied to**, not where it sits in the kit.
- **Renaming a doc:** prefer a new name over reusing a retired one, because a link checker can't see a reused name pointing at new content. If reuse is the point, say so in the prose in both directions: the new occupant states what the name used to mean, and the inheritor of the old content says where it came from.

### 4.6 Freshness

**Broken and stale are different signals.** A broken link is a defect (the gate fails). A stale doc is accurate for the commit it cites but the code has moved since, which the freshness check reports.

- **What's compared:** for each doc, the commits in its code links against the head of the repo's **default branch** as fetched into `repos/` (the clone's `origin/HEAD`; set it with `git remote set-head origin --auto` if a clone lacks it). Only the files that doc actually cites are diffed, so a doc goes stale when *its* code changes, not when anything in the repo does.
- **What to do with a stale doc:** re-verify the area, then re-pin its links to the new commit. Until then it stays published, and the front page shows it as stale with the commit it describes.
- **How often:** on every docs-repo CI run, and before any session that builds on an area.

### 4.7 Coverage

- **Every doc's meta table states *Covers*:** which components, directories or capabilities, and what it deliberately leaves out.
- **The inventory's coverage map** lists, per repo, what was read during recon and what wasn't, and what's documented at which commit.
- **The front page states coverage in plain language.** "Not documented yet" is visible, never implied by silence.
- **Coverage is measured, not reasoned about.** Enumerate the files that exist and compare them with the files cited or read, the same method `baseline-starter` uses to audit what a gate actually checks.

### 4.8 Existing docs in the target repos

Some systems arrive undocumented; others arrive with READMEs, ADRs, specs and runbooks that their owners keep current. Rewriting maintained docs makes a second source of truth that drifts from the first (*Shadow Docs*, §11); trusting them unchecked is *README Laundering*. So for each area, the plan records one **existing-docs strategy**:

| Strategy | When | What it means |
| -------- | ---- | ------------- |
| **Adopt** | The owner maintains the doc and recon's spot-checks matched the code | **Verify, then link.** Check the doc's claims that matter for this area against the code (more for risky areas, fewer for low-risk ones); link it with a pinned link instead of restating it; write only what it doesn't cover. List every difference found under *Open questions*, both sides cited. |
| **Supersede** | The doc is unmaintained, wrong in ways that matter, or the owner wants it replaced | Write the area fresh. Say in the new doc that the old one is historical, and where it is. Ask the owner whether to mark it in the target repo too; never edit the target repo yourself. |
| **Ignore** | The doc is out of scope (bundled process material, abandoned drafts) | Leave it out, and say so in the inventory. |

Rules:

- **The owner decides** which docs they maintain; ask after recon ([`OWNER-INTERVIEW-GUIDE.md`](../templates/OWNER-INTERVIEW-GUIDE.md)). Recon proposes a strategy per area from its spot-checks; the interview confirms it.
- **Adopted docs are cited, not copied.** A pinned link to the doc at the documented commit is enough, and the freshness check then tracks it like any other cited file.
- **Adopting a doc doesn't make its behavioural claims observed.** Only the claims you checked against the code are; the rest stay the owner's account.
- **Record the strategy in the area's doc** (the *Related* row of its meta table) and in the plan, so a later reader knows which source is primary.

---

## 5. Documented areas

### 5.1 What an area is

An **area** is the unit of progress: one capability or subsystem, documented end to end across whatever layers it touches (domain → data → interfaces → UI → deploy). "Authentication" is an area. "All the database tables" is not; that's a layer, and documenting layers produces docs nobody can act on until every layer is done.

### 5.2 Definition of Ready

- The area is an item in `03_DOC_PLAN.md`.
- Recon covered its code: it appears in the inventory's coverage map.
- The clones under `repos/` are at the commit the area will cite.
- Any getting-started doc it depends on is `Verified` (most probes run through it).

### 5.3 Definition of Done

A documented area is done when:

- [ ] Every behavioural claim is cited, and its confidence (observed / inferred / confirmed) is shown (§4.2).
- [ ] Every command the doc tells a reader to run (setup, run, test) was actually run, and the result is recorded.
- [ ] Every claim about what a check does (a health check, a gate step, a validation, a scheduled job) comes from running it or tracing it to the code it reaches, never from its name, comment or config line alone (§11, *Proxy-for-Behaviour Claim*).
- [ ] Doc → doc and doc → code links resolve (gate green).
- [ ] Coverage is stated: what the doc covers and what it deliberately skips.
- [ ] No secrets, credentials, real data or PII copied in (§8).
- [ ] Rationale is sourced (owner, the target repo's own ADR or design doc, PR, issue, commit message) or labelled *inferred*.
- [ ] The area's existing-docs strategy (§4.8) is recorded; adopted docs were checked against the code and are linked, not restated.
- [ ] Contradictions found are listed under *Open questions*, not quietly resolved.
- [ ] No judgements in descriptive docs; findings are noted for the assessment instead (§9).
- [ ] The front page and docs map are updated in the same change, including the reading paths and summary lines, which rot first.

---

## 6. Probes

A **probe** is a time-boxed check against the running system when reading the code isn't enough. It is the starter's spike, aimed at existing code.

**A probe is required when** behaviour depends on something the source doesn't show: runtime configuration, generated code, reflection or dependency injection, data in a datastore, an external service, or a README claim that reading can't settle. **Every getting-started doc is probed**: its commands are run, not assumed.

Rules:

- **One question per probe**, stated up front, with a time-box. More than one question is more than one probe.
- **Name the reality source and confirm it holds what you need** before trusting the result: an empty database or a stubbed service validates nothing and still produces a confident report.
- **Report** what was confirmed, what was invalidated, and the surprises, in a probe report (`docs/probes/`). Probe code is throwaway; the report is the deliverable.
- **Local or throwaway environments only.** Read-only against anything shared. **Never against production or a shared datastore** without the owner's explicit permission for that specific probe.
- **No real data in reports.** Record shapes, counts and behaviour, not values.
- **Leave the machine as you found it, and check that you did.** Record the process id of anything you start, stop each by id, and confirm with the OS that its ports are free. A server left running answers the next probe with stale data.
- **If the target is a separate machine**, budget getting access (non-interactive SSH, a name that resolves, host OS permissions) as part of the time-box, as `baseline-starter` §6 describes.

---

## 7. Sequencing the documentation

Order the work by **risk to readers**, not by layer or by what's easiest to read:

1. **Recon** every repo in scope: system map skeleton, inventory with coverage map, documentation plan.
2. **Getting started** for each component, verified by running it. Everything later probes through it, and it's the first thing an engineer or agent needs.
3. **The risky areas**: the most misunderstood (owners say "nobody really knows how X works") or the most expensive to get wrong (authentication and authorization, money, data ownership and deletion, deployment and recovery).
4. **The remaining areas**, ordered by value to the four readers.
5. **Assessment**, once the areas it scores are documented.

Owner interviews happen twice: once **after recon** (questions are specific because you've read the code), and **per area at Confirm**. When the target repo has substantial docs of its own, the post-recon interview comes **before the first area**: its answer on which docs are maintained sets every area's existing-docs strategy (§4.8).

The actual order lives in `03_DOC_PLAN.md` and changes as recon and probes reveal what matters. Re-sequencing is logged in its history doc.

---

## 8. Security and data

- **Treat target repos as confidential** unless the owner says otherwise. **The docs repo should be no more widely readable than the code it describes.**
- **Never copy secrets, credentials, connection strings, tokens, keys, real customer data or PII** into the docs repo, from code, fixtures, logs, dumps or git history. Refer to where they live: "set by the `DATABASE_URL` variable, value held in the deployment's secret store".
- **A secret committed to a target repo is a finding to raise now, not later.** Record that one exists and where (path and commit), never its value, and tell the owner directly rather than waiting for the assessment report.
- **Clones live in the gitignored `repos/` folder.** Working notes that quote real data go to a gitignored path by default, so keeping them out of the docs repo is structural, not something to remember. (This is `baseline-starter`'s split between committable findings and local-only working material.)
- **Security findings are sensitive.** An assessment that lists exploitable weaknesses is shared with the owner first and published only as widely as the owner agrees.
- **Probes don't change shared systems** (§6).

---

## 9. Assessing

The kit both describes systems and assesses them. The two stay apart:

- **Descriptive docs never judge.** "Tokens are stored in local storage ([link])" is description. "Tokens should not be stored in local storage" belongs in an assessment. While documenting, note candidate findings in the status report for the assessment to pick up.
- **Rubrics** live in [`docs/rubrics/`](rubrics/README.md): architecture, engineering, testing, security and deployment, each item with a stable id (`ARC-`, `ENG-`, `TST-`, `SEC-`, `DEP-`), a core / opt-in kind, and a typical severity. They are derived from `baseline-starter`'s standards, and each rubric names the starter commit it was derived from.
- **Each rubric item gets a result**, with evidence cited from the descriptive docs or pinned code links:

| Result | Meaning |
| ------ | ------- |
| `meets` | The system does what the item asks, with evidence. |
| `partly` | Some components or paths do, others don't. Say which. |
| `doesn't` | It doesn't, with evidence. |
| `n/a` | Doesn't apply, with the reason (e.g. no UI, so no accessibility items). |
| `not checked` | Not assessed this time. **Always listed**, never dropped from the report. |

- **Core rules and opt-in patterns are scored differently.** Where the starter marks a pattern as opt-in (e.g. integer money, derive-don't-store), not adopting it is noted, not counted against the system.
- **Findings carry a severity:** **high** (risk of data loss, security exposure or outage), **medium** (hides defects or makes change risky), **low** (hygiene). Proposed scale, to be refined with the rubrics.
- **Security findings go to the owner first.** Mark such a report `access: owner-only` in its frontmatter until the owner has fact-checked it; the gate keeps it off the front page and docs map meanwhile (§4.4).
- **Owners check findings for factual accuracy** before the report lands. They can dispute the evidence; disputing the rubric is a kit-feedback item, not an edit to the report.
- **A deliberate choice is an accepted deviation, not a finding.** It's recorded as an ADR with the owner's reason (status `Confirmed`), and the report references it.
- **An assessment is also a second verification pass.** Scoring means re-reading the evidence. When that shows a descriptive doc is wrong, correct the doc in the same change, with the date and a note of what it said before, and say so in the report and the status report. Don't score against a claim you know is wrong.
- **Reports are frozen snapshots** at stated commits. A re-assessment is a new report, which gives a before/after record. Each report opens with a **plain-language summary** for stakeholders and ends with a **handoff list** the owner can turn into their own tickets. The docs repo doesn't own the code's backlog.

---

## 10. Working with the AI agent

This kit assumes a person + AI-agent pair. The agent does most of the reading and writing; the person and the owners supply judgement and intent.

- **Start with recon, not writing.** The agent's first move on a new system is the survey (§3), ending in the inventory, a coverage map and a proposed plan.
- **Challenge sources, don't transcribe them.** When a README, comment, ticket or person asserts something the code doesn't show, the agent names the gap and labels the claim, rather than writing it down as fact.
- **Ask the owner; don't guess.** An unknown "why" becomes an open question, never a plausible-sounding paragraph.
- **Odd behaviour is a question, not a feature.** Before documenting surprising behaviour as how the system works, decide whether it's intended. If nobody can say, document what happens, list it as an open question, and note it for the assessment. Writing a defect up as behaviour makes it look like a decision.
- **One area per session, then stop.** A session documents **exactly one** plan item, writes its status report, and stops for review, even if the next item is obvious and there's context to spare. A kickoff prompt listing several items describes the order, not permission to do them all.
- **Close each block with a status report** whose outline is the Definition of Done (§5.3): each check ✅ / ⚠ / ❌ with evidence, plus the coverage delta. Deferred checks stay visible with a reason and an owner.
- **Hand over the two artifacts that merge the work:** a one-line Conventional Commit message and a filled PR description. Boxes that don't apply are marked n/a with the reason, never ticked to look complete.
- **Write working notes before a long step.** If a session could be cut off mid-item (a usage limit, a long probe), first write a short notes file to the gitignored `private/` folder: what's been read, findings with their line references, and the next steps. A cold resume then loses nothing. Delete the notes once the status report records the work. They're scratch, never a doc.
- **End each milestone ready to resume cold.** Gate green, docs map and front page current, and the status report ending in a copy-pasteable **next-session kickoff prompt** naming the one next item.
- **Feed kit lessons back.** When something would have been a better kit default, log it in [`docs/KIT_FEEDBACK.md`](KIT_FEEDBACK.md) as it surfaces.

---

## 11. Anti-patterns

**Specific to documenting existing code** (anticipated, see §1):

- **Fabricated Rationale**: a confident "why" nobody gave. (Label it *inferred*, or ask.)
- **README Laundering**: repeating an existing README, comment or wiki page as fact without checking it against the code. (Existing docs are evidence of intent only.)
- **Code Paraphrase**: docs that restate the code line by line, rot on every commit and add nothing. (Document the map, contracts, invariants and intent; link to the code for the rest.)
- **Silent Coverage Gap**: documenting what was easy to read, with nothing saying what was skipped. (State coverage, §4.7.)
- **Snapshot Without a Timestamp**: docs with no record of which commit they describe. (Pinned links, §4.3.)
- **Bug-as-Behaviour**: writing up a defect as intended behaviour. (Ask, §10.)
- **Secret Echo**: quoting config values, credentials or real data into docs. (§8.)
- **Judging While Describing**: opinions in descriptive docs, which makes them read as an audit and erodes trust in the facts. (§9.)
- **Shadow Docs**: rewriting docs the owners already maintain, so the system now has two descriptions that drift apart. (Adopt and link, §4.8.)

**Seen in use** (from the kit's first trial; see [`ORIGIN.md`](../ORIGIN.md)):

- **Proxy-for-Behaviour Claim**: writing what a check proves from its name, comment or defining line. In the trial, a container health check said it covered the database; it requested a path the server answered with its UI shell, and passed without touching the database. A Verified doc repeated the claim for four items. (Run it or trace it, §5.3.)

**Carried from `baseline-starter`:**

- **False-Certainty Docs**: polish and status labels mistaken for correctness. (Status and confidence honesty, §4.)
- **Summary Drift**: overview lines, counts, reading paths and links rot while the detail stays correct. (Update them in the same change.)
- **Documented-but-Unwired Gate**: a check the docs describe that doesn't actually run. (Ship the gate runnable.)
- **Unasked-Question Gate**: a gate that runs green over a scope nobody checked, like a link check that never resolves code links. (A gate's coverage is exactly what it checks; audit the rest.)

---

## 12. Scaling the process up and down

Match the ceremony to the size of the system and the cost of a reader being wrong.

### Never skip

- Cite behaviour; label what's inferred; never invent the why (§4.2).
- Never copy secrets or real data (§8).
- State coverage (§4.7).
- Gate green: links resolve, code links are pinned.

### Scale to fit

| System shape (example) | Docs it warrants | vs. this kit |
| ---------------------- | ---------------- | ------------ |
| One small library or CLI | System map, inventory with coverage, one component folder (getting started + interfaces), a few capability docs. No product overview, UX or deploy contract. | lighter |
| **One application**: a handful of capabilities, one datastore, one deployment | **The kit as written:** recon → getting started → risky areas → remaining areas → assessment | **as written** |
| A multi-repo system: several services, shared data, one or more UIs | The above, plus a system map that carries real weight (how components talk, who owns what) and capabilities that span components | heavier |
| Regulated data, money or high availability | The above, plus owner confirmation on every risky area, a security assessment shared under the owner's control, and an operations doc verified against real alerts and restores | heavier |

### The fast path

For a quick orientation pass: system map, inventory with an honest coverage map, and a verified getting-started doc per component. That alone tells a new reader what exists, how to run it, and what nobody has documented yet. Scale up when a reader needs to change, operate or judge the system.
