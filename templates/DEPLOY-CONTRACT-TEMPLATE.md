---
id:     DOC-<component>-deploy-contract  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:   deploy-contract
status: Draft  # Draft → Verified → Confirmed
plan-item: <SYS-A##>
---
<!--
DEPLOY CONTRACT TEMPLATE — copy to docs/components/<name>/deploy-contract.md, for a component that is deployed. The interface between the component and whoever runs it, written for an operator who may not have the source checked out. It records the deployment AS IT IS: what's built, how it's configured, how it's started, checked, backed up and rolled back. Each fact is cited to the code or config, or labelled (confirmed: <name>, <YYYY-MM-DD>) when it comes from the operator. Unknowns are marked open, never quietly left out. Delete sections that don't apply; keep the headings you use, so operators find the same shape everywhere.
-->

# Deploy Contract — <component> on <host / platform>

| Field        | Value |
| ------------ | ----- |
| Status       | Draft · Verified · Confirmed |
| Component    | <name> |
| Code         | <org/repo @ short hash> |
| Reader       | Operators (who may not have the source) |
| Covers       | <environments> · Doesn't cover: <…> |
| Last updated | <YYYY-MM-DD> |

> State guarantees, not implementation. Where the guarantee is only the operator's account, say so.

## 1. Artifact

| | |
| --- | --- |
| What's built | <image · package · binary · static bundle> |
| Built by | <pipeline, linked> |
| Published to | <registry / location; whether pulling needs credentials> |
| Tags / versions | <scheme> |
| Base / runtime | <base image or runtime, cited> |
| Runs as | <user; non-root?> |
| Pinned how | <digest · tag · version> |

## 2. Ports

| Port | Serves | Evidence |
| ---- | ------ | -------- |
| `<port>` | … | <link> |

What is **not** exposed, and how that's ensured, if known.

## 3. Environment

**Names only. Never values.** Say which are secrets and where secret values come from.

| Variable | Required | Default | Purpose | Secret? | Evidence |
| -------- | -------- | ------- | ------- | ------- | -------- |
| `<VAR>` | yes · no | <default in code, or none> | … | yes · no | <link to where it's read> |

## 4. Dependencies and state

- **Must exist before it starts:** datastores, queues, other components, volumes.
- **Holds state:** what, where, and what's safe to destroy.
- **Created on first start** vs. what the operator must provision.

## 5. Transport and session security

TLS termination, cookie flags, CORS, and anything that behaves differently behind a proxy, as configured, cited.

## 6. Health

**Run every check, or trace the exact path it requests to the handler that answers it, before this contract is Verified.** A check's name, its comment and the line that defines it are claims, not evidence. Compare what a pass proves with what the check actually reaches. For example, a container check on a path the server answers with its UI shell passes without touching the database.

| Endpoint or check | What a pass actually proves | How it was checked | Evidence |
| ----------------- | --------------------------- | ------------------ | -------- |
| `<path>` | <process up · dependencies reachable · …> | <run (probe) · traced to its handler> | <probe or handler link> |

## 7. Operations

How each is done today, cited or operator-confirmed. Mark each as **exercised** (with when) or **not known to have been exercised**.

| Operation | How | Exercised? |
| --------- | --- | ---------- |
| First start | … | … |
| Upgrade | … | … |
| Rollback | … | … |
| Backup | … | … |
| Restore | … | … |

- **Does a backup carry identity** (users, sessions, credentials), or only domain data?
- **After a restore or reset, can a person still sign in?** How?
- **On a brand-new install, how does the first user come to exist?**

## 8. Data at rest

Encryption, where data lives on disk, who can read it. Unknowns marked open.

## 9. Change policy

What operators have been able to rely on (ports, variable names, health path, base path), and how breaking changes have been communicated so far.

## 10. Demo or non-production instances

If there's a demo, staging or preview instance: how it's isolated from production (separate data, credentials, network), as configured. Delete if none.

## 11. Open questions

| Question | Evidence | For | Status |
| -------- | -------- | --- | ------ |
| … | … | <operator / owner> | open |
