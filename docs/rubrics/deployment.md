---
id:     DOC-RUBRIC-DEPLOYMENT
type:   rubric
status: Proposed
---
# Rubric — Deployment (`DEP-`)

| Field        | Value |
| ------------ | ----- |
| Status       | Proposed |
| Derived from | `baseline-starter` `docs/DEPLOYMENT.md` @ `8b598d5`, plus the operational-readiness checklist in `templates/NFR-TEMPLATE.md` §7 and `templates/DEPLOY-CONTRACT-TEMPLATE.md` |
| Evidence     | Deploy contracts, `07_OPERATIONS.md`; operator and owner answers |
| Scoring      | See the [rubrics index](README.md) |

> Much of this rubric depends on facts outside the code (what's actually been exercised, how production is reached). Where only the operator's word is available, cite it as `(confirmed: …)`. Where nothing is available, the result is `not checked`, not `meets`.

## Identity and first use

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| DEP-01 | Every path that resets, seeds or restores a store (dev, demo and tooling included) states whether it carries identity, and a person can still sign in afterwards. | core | the system has sign-in and any reset/seed/restore path | Deploy contracts §7; seed and restore scripts | high | §3 |
| DEP-02 | On a brand-new install, the first user can be created through documented steps. | core | the system has sign-in | Deploy contracts §7 | medium | §3 |

## Artifact and runtime

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| DEP-03 | Where one process serves both a UI and its API, the API is namespaced under a base path. | core | one origin serves UI and API | Route registration | medium | §1 |
| DEP-04 | Deployments pin artifacts by digest or exact version, not by a movable tag. | core | the system is deployed from built artifacts | Deploy contracts §1; stack files | low | Deploy contract §1 |
| DEP-05 | The runtime runs as a non-root user. | core | the system runs in containers or on servers | Deploy contracts §1 | medium | Deploy contract §1 |
| DEP-06 | The datastore and other internal services are not exposed publicly. | core | always | Deploy contracts §2 | high | Deploy contract §2 |
| DEP-07 | Transport and session security is set deliberately: TLS, cookie `Secure` / `SameSite`, behaviour behind a proxy. | core | the system serves traffic | Deploy contracts §5 | high | Deploy contract §5 |
| DEP-08 | Health checks exist, and what a pass actually proves is stated. | core | the system is deployed | Deploy contracts §6 | low | Deploy contract §6 |

## Recovery and readiness

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| DEP-09 | Backups exist, and a restore has actually been done. | core | the system holds data worth keeping | `07_OPERATIONS.md` §5; deploy contracts §7 (*Exercised?*) | high | NFR §7 |
| DEP-10 | Deploy and rollback are documented, and rollback has been exercised. | core | the system is deployed | Deploy contracts §7 | medium | NFR §7 |
| DEP-11 | Logs, metrics and alerts are live in production, not only planned. | core | the system runs in production | `07_OPERATIONS.md` §4 | medium | NFR §7 |
| DEP-12 | Each alert has a runbook, and someone is responsible for responding. With no alerting at all, this is `doesn't`, not `n/a`. | core | the system runs in production | `07_OPERATIONS.md` §7 | low | NFR §7 |
| DEP-13 | Secrets are rotated on a plan, not only stored. | core | the system has secrets | `07_OPERATIONS.md` §8 | medium | NFR §7 |

## Demo instances

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| DEP-14 | A demo instance is a separate stack from the same artifact, with its own data, credentials and network, and its datastore address is fixed rather than taken from the environment. | opt-in | the system has a demo instance | Deploy contracts §10 | low | §4 |
| DEP-15 | That isolation is verified statically (from rendered stack config) before anything starts. | opt-in | the system has a demo instance | Validation harness | low | §5 |

**Cross-references:** the deny-by-default build context is scored under `SEC-06`; structured logging under `ENG-11`; configuration validated at startup under `ARC-08`.

**Changes:** 2026-12-11: DEP-12 applies to any production system, so having no alerts scores `doesn't` rather than escaping as `n/a` (K18, first trial).
