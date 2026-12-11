---
id:     DOC-RUBRIC-ARCHITECTURE
type:   rubric
status: Proposed
---
# Rubric — Architecture (`ARC-`)

| Field        | Value |
| ------------ | ----- |
| Status       | Proposed |
| Derived from | `baseline-starter` `docs/ARCHITECTURE.md` @ `8b598d5` |
| Evidence     | Mostly `05_ARCHITECTURE.md` and the domain model; code links for specifics |
| Scoring      | See the [rubrics index](README.md) |

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| ARC-01 | Code is organised into identifiable layers (presentation, application, domain, adapters), or an equivalent separation, in each component. | core | always | The layer table in `05_ARCHITECTURE.md` §2 | medium | §1 |
| ARC-02 | Dependencies point inward: domain and pure-logic code import no framework, datastore client or platform I/O. | core | always | Imports in domain code; dependency graph | medium | §1, §2 |
| ARC-03 | Only the data-access layer imports the datastore client or SDK. | core | the component uses a datastore | Where the client is imported. **An equivalent separation can meet it:** if the services are the data-access layer by a recorded design (an ADR), score `meets` when nothing above them (routes, UI, domain) imports the client. If the design isn't recorded, ask the owner before scoring | medium | §2 |
| ARC-04 | Presentation code never reaches the datastore directly; it goes through services. | core | the component has a UI or route handlers | Route handlers / UI code that query directly | medium | §2 |
| ARC-05 | Domain logic is pure: no I/O, and time and randomness are passed in rather than reached for. | core | always | `05_ARCHITECTURE.md` §4 (where I/O happens) | low | §1 |
| ARC-06 | Cross-cutting context (auth, tenancy, logging) is passed in, not reached for from deep inside pure code. | core | always | `05_ARCHITECTURE.md` §5 | low | §2 |
| ARC-07 | Boundary rules are enforced by tooling (lint rules, module boundaries), not only by review. | core | always | Lint or build config with import restrictions | low | §2 |
| ARC-08 | All configuration comes from the environment and is validated at startup, failing loudly when missing or invalid. | core | always | Config loading code; startup behaviour with a missing variable (probe) | medium | §4 |
| ARC-09 | Expensive-to-reverse choices (stack, datastore, auth model, money representation, API style) are recorded somewhere findable with their reasons. | opt-in | always | ADRs, design docs or PR discussions in the repos | low | §3 |

**Cross-references:** secrets in configuration are scored under `SEC-01` and `SEC-04`; layer-related testability under `TST-01`.

**Changes:** 2026-12-11: ARC-03's evidence names the "equivalent separation" case (K16, first trial).
