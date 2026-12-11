<!--
PULL REQUEST TEMPLATE — carry as-is. This checklist mirrors the documentation Definition of Done in docs/00_WAYS_OF_WORKING.md §5.3. Fill it in as the work finishes, not at review time (§10): that is when a box you can't honestly tick is still cheap to fix.

An unchecked box is one of two things, and they are not the same:
  • APPLIES but isn't done → say why under "Carries / follow-ups".
  • DOESN'T APPLY to this change → mark it "n/a — <reason>" (e.g. "n/a — kit tooling only").
Never tick a box to make the list look complete. A falsely green checklist spends the reviewer's trust on a claim nobody checked.
-->

## What & why

<!-- One or two sentences: what this change documents, assesses or fixes, and why now. -->

## Linked

- **Plan item:** <`SYS-A##` / `SYS-R##` / `SYS-X##` from `docs/03_DOC_PLAN.md`>
- **Docs added or changed:** <links>
- **Code described (repo @ commit):** <org/repo @ short hash, …>
- **Probes / owner input:** <probe reports; who was asked, when>

## Type of change

- [ ] **Recon** (inventory, coverage map, plan)
- [ ] **Documented area** (new or refreshed)
- [ ] **Probe** on its own
- [ ] **Assessment**
- [ ] **Kit, process or tooling** (no system docs changed)

## Definition of Done ([`docs/00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §5.3)

**Evidence**
- [ ] Every behavioural claim is cited (pinned code link, probe or person), or labelled `(inferred)`.
- [ ] Rationale is sourced or labelled `(inferred)`; nothing is attributed to a person who didn't say it.
- [ ] Every command the docs tell a reader to run was actually run; the result is recorded.
- [ ] Contradictions are listed under *Open questions* with both sides cited, not resolved.
- [ ] No judgements in descriptive docs; candidate findings are in the status report.

**The gate** (`python3 scripts/check-docs.py`)
- [ ] Green: doc links resolve, code links are pinned and exist in the clones, labels are well-formed.
- [ ] Sourcing report read: sections it lists are either fixed or deliberately left, and named below.
- [ ] Freshness report read: no doc in this change cites code that has since moved, or it's noted below.

**Coverage & safety**
- [ ] Each changed doc states what it covers and what it doesn't; the coverage map is updated.
- [ ] No secrets, credentials, real data or PII copied in; nothing from `repos/` committed.
- [ ] No probe touched production or a shared datastore without the owner's explicit permission.

**Summaries in the same change**
- [ ] Front page (`README.md`), docs map and reading paths updated where this change affects them.
- [ ] Status report written, ending with a next-session kickoff prompt for **one** next item.

## Assessments only

- [ ] Every rubric item scored, including `n/a` (with reason) and `not checked`.
- [ ] Owner fact-checked the findings: <who, date>.
- [ ] Security findings shared with the owner first; who may read this report is agreed: <who>.

## Carries / follow-ups

<!-- Anything deferred; any box left unchecked and why; sections the sourcing report listed that stay as they are; open questions waiting on an owner. Be honest here. -->

---
Commits follow **Conventional Commits** (`docs:` / `feat:` / `fix:` / `chore:` / `refactor:` / `test:`).
