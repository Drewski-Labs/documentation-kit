---
id:     DOC-RUBRIC-SECURITY
type:   rubric
status: Proposed
---
# Rubric — Security (`SEC-`)

| Field        | Value |
| ------------ | ----- |
| Status       | Proposed |
| Derived from | `baseline-starter` `docs/SECURITY.md` @ `8b598d5` (plus build-context rules from `docs/DEPLOYMENT.md` §2) |
| Evidence     | Inventory (config, sensitive material), architecture §5, interfaces, deploy contracts; probes for behaviour |
| Scoring      | See the [rubrics index](README.md) |

> **Findings from this rubric are sensitive.** Share the report with the owner first, and publish it only as widely as the owner agrees ([`00_WAYS_OF_WORKING.md`](../00_WAYS_OF_WORKING.md) §8). Never put a secret's value in a finding; give its location only.

## Secrets and data

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| SEC-01 | No secrets are committed, in the current tree or in history. | core | always | Inventory §6 (sensitive material); a secret scan run as a probe | high | §1 |
| SEC-02 | No real or confidential data is committed (fixtures, dumps, exports, logs). | core | always | Inventory §6; fixture contents (shapes only) | high | §1 |
| SEC-03 | `.gitignore` excludes env files, keys and local data paths. | core | always | `.gitignore` | medium | §1 |
| SEC-04 | Configuration and secrets come from the environment; only an example env file is tracked. | core | always | Tracked env files; config loading | medium | §1 |
| SEC-05 | Secrets, tokens and credentials are never logged. | core | always | Logging calls around auth and config; a probe of log output | high | §1 |
| SEC-06 | A build context that leaves the machine (e.g. an image build) is deny-by-default: everything excluded, then exact inputs allowed back. | core | the system builds images or similar artifacts | The build ignore file | medium | DEPLOYMENT §2 |

## Input and output

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| SEC-07 | Output is encoded for its sink; no queries or markup are built by concatenating untrusted input. | core | always | Query construction; templating; raw HTML insertion | high | §2 |
| SEC-08 | Error responses don't leak stack traces, secrets or internal identifiers. | core | the component exposes an interface | Error handling; a probe that triggers an error | medium | §2 |
| SEC-11 | CORS is an explicit allowlist of origins and methods, never `*`. | core | a browser calls an API on another origin | CORS config | medium | §2 |

## Authentication and authorization

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| SEC-12 | Sign-in and recovery flows don't reveal whether an account exists, including through timing. | core | the system has sign-in or recovery | Responses for known vs. unknown accounts (probe) | medium | §3 |
| SEC-13 | Passwords are stored with a strong, salted, memory-hard KDF. | core | the system stores passwords | Hashing code and parameters. **Name the reference** used to judge the parameters (e.g. a current password-storage guide, dated), or leave that judgement to the owner and say so | high | §3 |
| SEC-14 | Sessions expire, and are invalidated on password reset and when an account is disabled. | core | the system has sessions | Session config and invalidation code | medium | §3 |
| SEC-09 | Authorization is default-deny and checked at the resource level, not only at routes or in the UI. | core | the system has more than one user or role | Architecture §5; interfaces *Authz*; a probe across users | high | §3 |
| SEC-10 | Every data query is scoped to the caller's tenant or owner, and cross-tenant access returns not-found rather than forbidden. | core | the system is multi-user or multi-tenant | Query scoping; a cross-tenant probe | high | §3 |
| SEC-15 | Roles, scopes and tokens follow least privilege. | core | always | Role definitions; service credentials' scopes | medium | §3 |

## Supply chain and privacy

| Id | Check | Kind | Applies when | Evidence to look for | Typical severity | Source |
| -- | ----- | ---- | ------------ | -------------------- | ---------------- | ------ |
| SEC-16 | A dependency or vulnerability scan runs in CI as a gate. | core | always | CI config | medium | §4 |
| SEC-17 | Dependency versions are pinned by a committed lockfile. | core | the ecosystem has lockfiles | Lockfiles in the repo | medium | §4 |
| SEC-18 | Only the data needed is collected, and reports, exports and logs don't expose more than intended. | core | the system handles personal data | Data model sensitive fields; export and log contents (shapes) | medium | §5 |
| SEC-19 | Tests use synthetic fixtures only, never real confidential data. | core | always | Fixture sources | high | §1 |

**Changes:** 2026-12-11: SEC-13 asks for a named reference for KDF parameters (K18, first trial).
