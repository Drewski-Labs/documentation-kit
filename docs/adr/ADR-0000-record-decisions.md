---
id:     ADR-0000
type:   adr
status: Proposed
---
# ADR-0000: Record decisions found in the code

| Field    | Value |
| -------- | ----- |
| Status   | Proposed (kit standard, see [`../00_WAYS_OF_WORKING.md`](../00_WAYS_OF_WORKING.md) §4.1) |
| Kind     | Meta: how ADRs work in a docs repo |
| Deciders | DrewskiLabs |

## Context

The system being documented was shaped by decisions: a framework, a datastore, an auth model, a way of representing money, a split into services. Most were never written down. Readers need to know **what** was decided (visible in the code) and **why** (usually not visible anywhere). Writing a confident "why" that nobody gave is the *Fabricated Rationale* failure ([`../00_WAYS_OF_WORKING.md`](../00_WAYS_OF_WORKING.md) §11).

Separately, assessments score the system against rubrics, and some differences from a rubric are deliberate choices. Those need a home that isn't "finding".

## Decision

We record decisions in `docs/adr/` as Architecture Decision Records, numbered sequentially (`ADR-0001`, `ADR-0002`, …), using [`ADR-TEMPLATE.md`](ADR-TEMPLATE.md). There are two kinds:

- **Recovered decision:** a significant choice observed in the code. The decision itself is cited, so it is observed. Its rationale is labelled `(inferred)` until an owner confirms it.
- **Accepted deviation:** a rubric item the system deliberately doesn't follow, with the owner's reason. Created when an owner says a finding is a deliberate choice; the assessment then references the ADR instead of listing a finding ([`../00_WAYS_OF_WORKING.md`](../00_WAYS_OF_WORKING.md) §9).

Rules:

- **One decision per ADR.**
- **Status:** recovered decisions start `Inferred` and become `Confirmed` when an owner confirms the rationale; accepted deviations are `Confirmed` from the start, because the owner is the source. Either can become `Superseded`.
- **Append-only.** When the code changes a recorded decision, write a new ADR that supersedes the old one and mark the old one `Superseded by ADR-XXXX`. Don't rewrite history.
- **Only record decisions worth a reader's time:** choices that are expensive to reverse, surprising, or that explain a lot of the code's shape. Not every library pick.
- **The docs repo doesn't make decisions for the code.** ADRs here describe decisions made by the system's owners. Decisions about the docs repo itself go in the documentation plan's history.

## Consequences

- Readers can tell decided-and-explained from decided-and-unexplained at a glance.
- Owner interviews have a concrete list of "why" questions to work through.
- Assessments stay honest: deliberate choices are recorded once, with a reason, instead of reappearing as findings.
