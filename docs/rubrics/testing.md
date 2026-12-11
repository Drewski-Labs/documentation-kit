---
id:     DOC-RUBRIC-TESTING
type:   rubric
status: Proposed
---
# Rubric — Testing (`TST-`)

| Field        | Value |
| ------------ | ----- |
| Status       | Proposed |
| Derived from | `baseline-starter` `docs/TESTING_STRATEGY.md` @ `8b598d5` |
| Evidence     | Inventory (tests, CI), getting-started §6 (test results at the documented commit), capability docs §9; probes |
| Scoring      | See the [rubrics index](README.md) |

## Test layers

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| TST-01 | Pure domain and library logic has unit tests, and most tests live at this layer. | core | always | Test locations and counts by layer | medium | §1 |
| TST-02 | Invariants (exact-quantity math, idempotence, ordering, tenancy scoping) have property tests, not only examples. | core | the system has such invariants | Domain model invariants vs. property-based tests | low | §1, §2 |
| TST-03 | Adapter-boundary integration tests run against a real ephemeral dependency rather than mocks. | core | the component uses a datastore or external service | Integration test setup | medium | §1 |
| TST-04 | Each critical journey has at least one end-to-end test through the running app and real API, including the browser-to-API seam where there's a browser client. | core | always | E2E tests vs. capability list | medium | §1 |
| TST-05 | An automated accessibility scan runs in the end-to-end suite, failing on serious/critical violations, and covers every user-facing surface (coverage is the list of scanned pages). | core | the system has a UI | Scan config and its page list vs. the screen inventory | medium | §1, §5 |
| TST-06 | Performance tests, where budgets exist, run at realistic volume and assert the statistic the budget names (nearest-rank percentile, warm-up discarded). | core | performance budgets are declared | Perf test code and helpers | low | §1, §4 |

## The gate

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| TST-07 | CI runs the same gate as local (typecheck, lint, format, tests, e2e, build), from one canonical set of commands. | core | always | CI config vs. documented local commands | medium | §3 |
| TST-08 | The default branch has no failing or skipped tests. | core | always | Getting-started §6 result at the documented commit; skip markers | medium | §3 |
| TST-09 | Tests need no manual setup: ephemeral dependencies boot as part of the run. | core | always | Getting-started probe | low | §3 |
| TST-10 | Gate coverage has been checked: typecheck and lint include every source directory (scripts and config included), or a comment says why not. | core | always | Typecheck/lint include patterns vs. tracked source files | low | §3 |

## What gets tested

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| TST-11 | Edge cases, error paths and UX states are tested, not only happy paths. | core | always | Capability docs §4/§9 (behaviours with no pinning test) | medium | §2 |
| TST-12 | A cold-start test provisions the first user through the UI from a genuinely empty store, without the suite's shared session. | core | the system has an access gate | E2E tests | medium | §5 |
| TST-13 | Data imports and migrations have a reconciliation test that passes on a good fixture and fails on a corrupted one. | opt-in | the system imports or migrates data | Import tests | low | §2 |

## Hygiene

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| TST-14 | Tests use fixed or injected dates; none depend on the real calendar. | core | logic depends on time | Date use in tests. **Two cases:** tests that read the real clock but build every fixture relative to it score `partly` (note the risk at boundaries such as month ends); tests whose assertions depend on the actual date score `doesn't` | low | §4 |
| TST-15 | Flaky tests are fixed or quarantined with a tracked issue, never ignored or retried until green. | core | always | Retry config, quarantine markers, owner account | low | §4 |
| TST-16 | The test harness starts the stack it tests against and fails fast if a port is taken, rather than attaching to a running dev server. | core | the system has integration or e2e tests | Harness setup | low | §5 |
| TST-17 | Lint excludes nested tool-created checkouts (worktrees, agent folders). | opt-in | always | Lint ignore config | low | §1 |

**Cross-references:** synthetic-only test data is scored under `SEC-19`.

**Changes:** 2026-12-11: TST-14's evidence separates relative fixtures from date-dependent assertions (K16); TST-06 now also owns the rule ENG-12 used to score (K17).
