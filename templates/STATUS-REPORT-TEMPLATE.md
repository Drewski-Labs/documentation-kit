---
id:        SR-<YYYY-MM-DD>-<slug>  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:      status-report
status:    Snapshot  # point-in-time; never edited after landing
plan-item: <SYS-A##>  # the ONE plan item this session worked on
---
<!--
STATUS REPORT TEMPLATE — copy to docs/status-reports/<YYYY-MM-DD>-<slug>.md. A point-in-time snapshot for clean handoffs between sessions, written so a fresh reader (or agent) can resume cold.

WHEN: at the end of every block (recon, a documented area, a probe run on its own, an assessment). Its spine is the documentation Definition of Done (docs/00_WAYS_OF_WORKING.md §5.3): each check ✅ / ⚠ / ❌ WITH EVIDENCE, deferred checks visible (⚠ + reason + owner), so the report never overstates "done". Right-size it: a typo fix gets a commit line, not a report.

HANDOFF: end with §10, a copy-pasteable next-session kickoff prompt naming exactly ONE next item.
-->

# Status Report — <YYYY-MM-DD>: <plan item id and name>

| Field  | Value |
| ------ | ----- |
| Status | Snapshot |
| Date   | <YYYY-MM-DD> |
| Author | <name / agent> |
| Item   | <SYS-A##: what this session worked on> |
| Code   | <repo @ short hash, for each repo this session cited> |

**Resume here:** one paragraph telling a cold reader exactly where things stand and what to do next.

## 1. What landed

| Doc | Change | Status now |
| --- | ------ | ---------- |
| <link> | <new · updated · re-pinned> | <Draft · Verified · Confirmed> |

## 2. Definition of Done

| Check | State | Evidence |
| ----- | ----- | -------- |
| Behavioural claims cited; confidence shown | ✅ / ⚠ / ❌ | … |
| Every command in the docs was run | … | <probe or output reference> |
| Every claim about a check was run or traced to its code | … | <probe or handler links> |
| Links resolve, code links pinned (gate green) | … | <gate output summary> |
| Coverage stated | … | … |
| No secrets, credentials, real data or PII copied | … | … |
| Rationale sourced or labelled `(inferred)` | … | … |
| Contradictions listed, not resolved | … | … |
| No judgements in descriptive docs | … | … |
| Front page and docs map updated in the same change | … | … |

## 3. Coverage delta

| Repo | Files cited or read before | Now | Δ | Notes |
| ---- | -------------------------- | --- | - | ----- |
| <org/repo> | … | … | … | <what's still not read> |

## 4. Owner input

Who was interviewed (role, date), which questions were answered, and which remain open. Delete if none this session.

| Person (role) | Date | Answered | Still open |
| ------------- | ---- | -------- | ---------- |
| … | … | <question ids> | <question ids> |

## 5. Candidate findings for the assessment

Things that looked wrong while documenting. Recorded here, **not** in the descriptive docs ([`00_WAYS_OF_WORKING.md`](../00_WAYS_OF_WORKING.md) §9). The assessment picks them up.

| What | Evidence | Rubric area (guess) | Seen before? |
| ---- | -------- | ------------------- | ------------ |
| … | <pinned link or doc link> | <architecture · engineering · testing · security · deployment> | <no · same pattern as <earlier status report § link>> |

**Patterns across areas.** When a candidate repeats one from an earlier area (the same kind of gap in another place), say so in *Seen before?* and link the earlier report. The assessment scores the pattern once, with every occurrence as evidence, instead of rediscovering it area by area.

## 6. Deferred and carried

| Item | Why | Owner / when |
| ---- | --- | ------------ |
| … | … | … |

## 7. Next steps

- …

## 8. Merge artifacts

**Commit message** (single line, Conventional Commits):

```text
docs(<scope>): <what changed, imperative, one line>
```

**PR description:** link to the opened PR, or the filled [PR template](../../.github/PULL_REQUEST_TEMPLATE.md) inline. Boxes that don't apply are marked **n/a with the reason**; §2 and §6 above are the honest source for what's done and what's still ⚠.

## 9. Commands and gotchas (cold start)

```sh
# fetch the clones to the commits the docs cite, run the docs gate, etc. — the exact commands
```

- Gotchas a fresh session needs to know.

## 10. Next-session kickoff prompt

<!-- Paste-ready text to start the NEXT session on the NEXT item: a specialisation of the "Resume" prompt in KICKOFF-PROMPT.md. NAME EXACTLY ONE ITEM and say the session stops after it. What comes afterwards can go below the prompt, labelled "for context only". -->

```text
You are resuming the <SYSTEM> docs repo (built with the baseline documentation kit) in a fresh context window. Get your bearings first:
- Read CLAUDE.md and docs/00_WAYS_OF_WORKING.md.
- Read the NEWEST file in docs/status-reports/ (this report): its "Resume here" has the state.
- Read docs/03_DOC_PLAN.md: the next item is <SYS-A## + one-line goal>.
- Check the clones under repos/ are at <repo @ commit, …>; fetch if needed and tell me if any have moved on.

Next item: <SYS-A## — the area, the components it spans, what "done" means>. Watch out for: <open questions, risky misunderstandings, probes likely needed, owner input needed>. Gate: <exact docs gate command>.

Confirm, in your own words, where things stand and the plan before writing anything. Cite every claim, label what's inferred, state coverage, never copy secrets, and never change the code repos.

Document THIS ONE ITEM only, then write the status report and stop for review. If it turns out to be small and you finish early, that is a reason to report, not to start the next item.
```
