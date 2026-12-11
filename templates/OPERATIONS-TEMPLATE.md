---
id:     DOC-OPERATIONS  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:   operations
status: Draft  # Draft → Verified → Confirmed
---
<!--
OPERATIONS TEMPLATE — copy to docs/07_OPERATIONS.md. What is measured, alerted on, backed up and restorable TODAY, system-wide, with evidence. Describes the current state: where something isn't in place, say so as a fact with its coverage ("no alerting config found in the repos in scope"), without saying it should be. Much of operations lives outside the code (dashboards, cloud consoles, runbooks in wikis): those facts come from the owner, labelled confirmed, or stay marked unknown. Per-component deploy details are in each component's deploy-contract.md.
-->

# Operations — <System>

| Field        | Value |
| ------------ | ----- |
| Status       | Draft · Verified · Confirmed |
| Owner        | <name> |
| Reader       | Operators; engineers on call |
| Code         | <repo @ short hash, for each repo cited> |
| Covers       | <components, environments> · Doesn't cover: <…> |
| Last updated | <YYYY-MM-DD> |

> **Outside the repos:** <what operational facts here came from the owner rather than the code, and what is still unknown>.

## 1. Environments

| Environment | What runs there | How it's reached | Evidence |
| ----------- | --------------- | ---------------- | -------- |
| <production · staging · …> | <components> | … | <link, or (confirmed: <name>, <YYYY-MM-DD>)> |

## 2. Performance and capacity

Budgets or targets declared anywhere (config, tests, docs), what's actually measured, and known limits. Volumes and growth from the owner if not in code.

| What | Declared target | Measured how | Evidence |
| ---- | --------------- | ------------ | -------- |
| … | <value, or none found> | <test · dashboard · not measured> | … |

## 3. Availability and reliability

Declared SLOs or error budgets (if any), timeouts, retries and degraded modes found in the code, and the owner's account of incidents.

## 4. Observability

| Signal | What's in place | Where configured | Evidence |
| ------ | --------------- | ---------------- | -------- |
| Logging | <structured? correlation id?> | … | <link> |
| Metrics | … | … | … |
| Tracing | … | … | … |
| Alerts | <what pages whom> | … | … |

## 5. Backups and restore

- **What's backed up**, how often, where, and by what mechanism.
- **Whether a backup carries identity** (users, sessions, credentials) or only domain data.
- **Whether a restore has ever been done**, and when (owner-confirmed; never assumed from the existence of a backup).

## 6. Deploy and rollback

Summary across components; the detail is in each component's `deploy-contract.md`. How a release goes out, how it's rolled back, and whether rollback has been exercised.

## 7. Runbooks and on-call

Which runbooks exist and where, who responds to what, and how incidents are handled, as the owner describes it.

## 8. Security operations

Dependency or vulnerability scanning in CI, how secrets are stored and rotated, and who can access production. Locations and mechanisms only, never secret values.

## 9. Open questions and contradictions

| Question | Evidence | For | Status |
| -------- | -------- | --- | ------ |
| … | … | <owner / operator> | open |
