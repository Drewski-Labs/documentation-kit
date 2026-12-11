---
id:     DOC-RUBRIC-ENGINEERING
type:   rubric
status: Proposed
---
# Rubric — Engineering (`ENG-`)

| Field        | Value |
| ------------ | ----- |
| Status       | Proposed |
| Derived from | `baseline-starter` `docs/ENGINEERING_STANDARDS.md` @ `8b598d5` |
| Evidence     | Capability docs, screen inventories, interfaces, getting-started, inventory; code links for specifics |
| Scoring      | See the [rubrics index](README.md) |

## Conventions

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| ENG-01 | Strong typing where the language allows; escape hatches (`any` and equivalents) are rare and justified. | core | the language has a type system | Type-checker config (strictness); count and spread of escape hatches | low | §1 |
| ENG-02 | All external input (requests, files, env, third-party responses) is validated at the boundary against an explicit schema; invalid input fails loudly. | core | always | Interfaces docs (*Input*: where validated); validation library use | high | §1 |
| ENG-03 | Errors are explicit; none are swallowed silently. | core | always | Empty catch blocks, ignored error returns, broad catches that log and continue | medium | §1 |
| ENG-04 | Interfaces return a consistent error shape. | core | the component exposes an interface | Interfaces docs §2 (error shape) | low | §1, §4 |
| ENG-05 | Infrastructure errors are mapped to domain errors at the boundary (a duplicate key is a conflict, not a leaked server error). | core | the component uses a datastore | Error mapping code; a probe that triggers a constraint violation | low | §4 |
| ENG-06 | No dead code or commented-out blocks left behind. | core | always | Inventory history signals; unused routes or modules. **Without a dead-code tool**, use lint's unused-variable and unused-import rules plus a search for modules nothing imports and routes nothing calls (ENG-07's evidence), and say which method was used | low | §1 |

## Usable and complete

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| ENG-07 | Capabilities are usable end to end: every exposed operation has a caller (client binding, UI, or a named external consumer). | core | always | Interfaces docs vs. capability docs; operations nothing calls | low | §2 |
| ENG-08 | Every UI screen handles empty, loading, error and success states (and permission-limited where relevant). | core | the system has a UI | Screen inventories §3 | medium | §2 |
| ENG-09 | User-facing surfaces meet WCAG 2.2 AA and respect reduced-motion preferences. | core | the system has a UI | Screen inventories §6; an automated scan run as a probe | medium | §2 |
| ENG-10 | Cold start: from an empty datastore, a new user can reach a working app using only the documented steps, with no out-of-band provisioning. | core | the system has an access gate | Getting-started docs; a probe from an empty store | medium | §2 |

## Observability and performance

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| ENG-11 | Structured logging with a correlation id across a request. | core | always | `07_OPERATIONS.md` §4; logging setup | medium | §5 |
| ENG-12 | *Retired 2026-12-11:* duplicated TST-06, which owns this rule. Score TST-06 instead. | retired | — | — | — | §5 |

## Delivery practice

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| ENG-13 | The repo's own docs are kept current with the code (overviews, setup steps, links). | core | the repo has its own docs | Inventory: existing-docs trust ratings; getting-started §7 (differences from the repo's instructions) | low | §2 |
| ENG-14 | Commits follow Conventional Commits. | opt-in | always | Commit history | low | §3 |
| ENG-15 | Trunk-based development with short-lived branches; each commit leaves the gate green. | opt-in | always | Branch and merge history; CI history | low | §3 |

## Opt-in patterns

Patterns that earned their place on past projects. Not adopting one is a note, not a finding, unless it caused an observed defect (see the [index](README.md)).

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| ENG-20 | Money and other exact quantities are integers in the smallest unit, with one conversion boundary; no floating-point money arithmetic. | opt-in | the system handles money or exact quantities | Domain model §6; money types and arithmetic | low | §4 |
| ENG-21 | Computed state is derived from its source log on read rather than stored and mutated. | opt-in | the system has log-like data (transactions, events) | Domain model §5 | low | §4 |
| ENG-22 | The clock is injected; no `now()` deep in logic. | opt-in | logic depends on time | Calls to the system clock outside adapters | low | §4 |
| ENG-23 | Data imports are idempotent and reconcile to a checkable invariant. | opt-in | the system imports data | Import code and its checks | low | §4 |
| ENG-24 | The founding schema migration is idempotent (safe to re-run). | opt-in | the component has migrations | The first migration | low | §4 |
| ENG-25 | Exports stamp their schema version, and the export → restore round trip is tested. | opt-in | the system exports or backs up data | Export format; round-trip test | low | §4 |
| ENG-26 | Demo or marketing seed data is synthetic, separate from the dev seed, and captured with its own reset-before-run lifecycle. | opt-in | the system has demo data or captures | Seed scripts | low | §4 |
| ENG-27 | The UI imports domain rules rather than reimplementing them. | opt-in | the system has a UI and a domain layer | Duplicated validation or calculations in UI code | low | §4 |
| ENG-28 | Server response types are shared with the client through a types-only contract, not hand-copied. | opt-in | a typed client calls a typed server | Duplicated type definitions | low | §4 |
| ENG-29 | Reporting rollups are computed from the existing data on read, not stored as separate aggregate tables. | opt-in | the system has reporting | Aggregate tables and how they're maintained | low | §4 |

**Cross-references:** default-deny authorization and tenant scoping are scored under `SEC-09` and `SEC-10`; dependency scanning under `SEC-16`; the gate under `TST-07`.

**Changes:** 2026-12-11: ENG-12 retired in favour of TST-06 ("scored in one place only"); ENG-06 gains a no-install fallback (K17, first trial).
