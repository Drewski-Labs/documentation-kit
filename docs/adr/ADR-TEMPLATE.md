---
id:         ADR-<NNNN>  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:       adr
status:     Inferred  # Inferred → Confirmed → Superseded (accepted deviations start Confirmed)
supersedes: <ADR-NNNN or omit>  # append-only: supersede, never edit
---
<!--
ADR TEMPLATE — copy to docs/adr/ADR-NNNN-<slug>.md (next number). One decision per ADR. Two kinds (see ADR-0000): a RECOVERED DECISION found in the code, whose rationale stays (inferred) until an owner confirms it; or an ACCEPTED DEVIATION from a rubric item, with the owner's reason. Append-only: supersede, don't edit.
-->

# ADR-XXXX: <short decision title>

| Field        | Value |
| ------------ | ----- |
| Status       | Inferred · Confirmed · Superseded |
| Kind         | Recovered decision · Accepted deviation |
| Decided      | <when, if history shows it (commit / PR date), or "unknown"> |
| Deciders     | <if known, from PRs or the owner; otherwise "unknown"> |
| Evidence     | <commits, PRs, issues, code links> |
| Confirmed by | <name, role, date, or "not yet"> |

## Context

The situation the decision answered, as far as it can be recovered: what the code looked like before (from history), the constraints visible in the code, and anything the owner has said. Label what's inferred.

## Decision

What was decided, stated as what the code does, and cited. "The system stores all monetary amounts as integer cents ([link], [link])."

## Rationale

Why. **Either** confirmed by an owner `(confirmed: <name>, <date>)`, **or** sourced from a PR, issue or commit message (linked), **or** labelled `(inferred)`. Never an unlabelled guess.

## Consequences

The effects visible in the code today, positive and negative, described rather than judged: what the decision makes easy, what it makes hard, what else had to be built because of it.

## Alternatives

Only alternatives with a source: tried and reverted in history, discussed in a PR, or named by the owner. Delete if none are known, rather than inventing them.

## Accepted deviation (delete for recovered decisions)

- **Rubric item:** <rubric and item>
- **Owner's reason:** … (confirmed: <name>, <date>)
- **Referenced by:** <assessment report(s)>

## Supersedes / superseded by

- Supersedes: <ADR-XXXX or —>
- Superseded by: <ADR-XXXX or —>
