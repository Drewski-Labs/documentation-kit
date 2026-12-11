---
id:     DOC-ADR-INDEX
type:   index
status: Living
---
# Decision records

| Field   | Value |
| ------- | ----- |
| Status  | Living |
| Reader  | Engineers joining, AI agents, assessors |
| Purpose | The index of decisions recorded for this system: recovered decisions found in the code, and accepted deviations from the rubrics. |

How ADRs work here is set out in [ADR-0000](ADR-0000-record-decisions.md). New ADRs start from [`ADR-TEMPLATE.md`](ADR-TEMPLATE.md). They are **append-only**: a changed decision gets a new ADR that supersedes the old one.

## Recovered decisions

Choices found in the code. Rationale stays `Inferred` until an owner confirms it.

| ADR | Title | Status |
| --- | ----- | ------ |
| [ADR-0000](ADR-0000-record-decisions.md) | Record decisions found in the code | Proposed (kit standard) |

## Accepted deviations

Rubric items the system deliberately doesn't follow, each with the owner's reason. Referenced from assessment reports instead of appearing as findings.

| ADR | Rubric item | Status |
| --- | ----------- | ------ |
| — | — | — |

> Add a row per ADR as it's written. When a decision is superseded, mark the old row `Superseded by ADR-XXXX` and add the new one; don't delete rows.
