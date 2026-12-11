---
id:        ASMT-<YYYY-MM-DD>-<slug>  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:      assessment
status:    Snapshot  # frozen when it lands; a re-assessment is a new report
plan-item: <SYS-X##>
---
<!--
ASSESSMENT REPORT TEMPLATE — copy to docs/assessments/<YYYY-MM-DD>-<slug>.md. Scores the system against the rubrics in docs/rubrics/ at stated commits, citing the descriptive docs as evidence (docs/00_WAYS_OF_WORKING.md §9). Frozen once it lands: never edited afterwards; a follow-up is a new report.

Before it lands: the owner checks findings for FACTUAL accuracy (they can dispute evidence; disputing a rubric item is kit feedback, not an edit). Security findings are sensitive: share with the owner first and publish only as widely as they agree. Never include a secret's value. To hold a report back, add `access: owner-only` to its frontmatter: the gate then fails any link to it from README.md or docs/README.md, while the plan and status reports can still link it. Remove the line once the owner has cleared the report.
-->

# Assessment — <System>: <scope>, <YYYY-MM-DD>

| Field        | Value |
| ------------ | ----- |
| Status       | Snapshot |
| Date         | <YYYY-MM-DD> |
| Assessor     | <name / agent> |
| Scope        | <components and rubrics assessed> |
| Code         | <org/repo @ full commit hash, for each repo> |
| Rubrics      | [`docs/rubrics/`](../rubrics/README.md), derived from `baseline-starter` @ <commit>, as of this docs repo's commit <short hash> |
| Fact-checked | <owner name, role, date, or "not yet"> |
| Access       | <who may read this report> |

## 1. Summary

For stakeholders, in plain language. Three to five sentences on the overall picture, then the most important findings, then what wasn't checked.

**Overall:** …

**Top findings:**

1. <one line, plain language> (<severity>, [F01](#f01-title))
2. …

**Not checked this time:** <the areas or items, briefly; the full list is in §6>.

## 2. Scope and method

- **Assessed:** <components, areas, rubrics>.
- **Evidence used:** the descriptive docs at their stated commits (list the main ones), plus these probes: <links>.
- **Not in scope:** <components or rubrics deliberately left out, and why>.

## 3. Results

**Totals:**

| Rubric | meets | partly | doesn't | n/a | not checked |
| ------ | ----- | ------ | ------- | --- | ----------- |
| Architecture | … | … | … | … | … |
| Engineering (core) | … | … | … | … | … |
| Engineering (opt-in) | … | … | … | … | … |
| Testing | … | … | … | … | … |
| Security | … | … | … | … | … |
| Deployment | … | … | … | … | … |

**Per item.** One table per rubric. Every item appears, including `n/a` (with the reason) and `not checked`.

### Architecture

| Item | Result | Evidence | Finding / ADR |
| ---- | ------ | -------- | ------------- |
| ARC-01 | meets · partly · doesn't · n/a · not checked | <doc or code link> | <F## · ADR-NNNN · —> |

### Engineering

| Item | Result | Evidence | Finding / ADR |
| ---- | ------ | -------- | ------------- |
| ENG-01 | … | … | … |

### Testing

| Item | Result | Evidence | Finding / ADR |
| ---- | ------ | -------- | ------------- |
| TST-01 | … | … | … |

### Security

| Item | Result | Evidence | Finding / ADR |
| ---- | ------ | -------- | ------------- |
| SEC-01 | … | … | … |

### Deployment

| Item | Result | Evidence | Finding / ADR |
| ---- | ------ | -------- | ------------- |
| DEP-01 | … | … | … |

## 4. Findings

One subsection per finding, most severe first. Each comes from a core item scored `partly` or `doesn't` (or an opt-in item that caused an observed defect, filed under the core item it breaks).

### F01: <title>

| | |
| --- | --- |
| Item | <rubric item id> |
| Severity | high · medium · low (<why, if it differs from the rubric's typical severity>) |
| Where | <components / paths> |

**What we found:** the facts, cited. No adjectives the evidence doesn't support.

**Why it matters:** the concrete risk: what could go wrong, for whom.

**Owner response:** <agreed · disputed evidence (what, and how it was resolved) · accepted deviation → ADR-NNNN>.

## 5. Accepted deviations

Rubric items the owner has confirmed as deliberate choices. Recorded as ADRs and referenced here instead of listed as findings.

| Item | ADR | Owner's reason (short) |
| ---- | --- | ---------------------- |
| … | <ADR-NNNN link> | … |

## 6. Not checked

Every item scored `not checked`, with the reason. Never dropped, so coverage stays honest.

| Item | Why not checked |
| ---- | --------------- |
| … | <out of scope · no evidence available · needed a probe that wasn't safe to run · time-box> |

## 7. Compared with the previous assessment

For a first assessment, keep this heading and write `n/a: first assessment.` Deleting the section breaks the section numbering the gate checks.

| Item | Before (<ASMT-id>) | Now | Note |
| ---- | ------------------ | --- | ---- |
| … | … | … | <resolved · new · unchanged · rubric item changed> |

## 8. Handoff for the owners

What the owners might act on, phrased so it can go straight into their own tracker. The docs repo doesn't track these items afterwards; the next assessment shows what changed.

- [ ] <action>: <finding id>, <severity>

## 9. Kit feedback

Rubric items that didn't fit this system, were ambiguous, or missed something important. Logged in `docs/KIT_FEEDBACK.md` too.

- …
