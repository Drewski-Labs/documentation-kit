---
id:     DOC-SYSTEM-MAP  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:   system-map
status: Draft  # Draft → Verified → Confirmed
---
<!--
SYSTEM MAP TEMPLATE — copy to docs/01_SYSTEM_MAP.md. The first stop for every reader: what the system is, which repos and components it's made of, who owns them, which commits the docs describe, and how the pieces connect. Seeded by recon (docs/02_INVENTORY.md §2–§3), then kept current as areas are documented. Descriptive only. Delete guidance text as you fill it in; keep the headings.
-->

# System Map — <System>

| Field        | Value |
| ------------ | ----- |
| Status       | Draft · Verified · Confirmed |
| Owner        | <who maintains this docs repo> |
| Reader       | Everyone: the first stop on every reading path |
| Covers       | <repos and components in §2–§3> · Doesn't cover: <anything deliberately out> |
| Last updated | <YYYY-MM-DD> |

## 1. The system in one paragraph

What it is, who relies on it, and the shape of it (how many components, roughly how they divide the work). Label intent `(inferred)` until an owner confirms it.

## 2. Repos and documented commits

The commit each repo was last documented at. Individual docs may cite other commits; the freshness check compares every doc's own citations ([`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md) §4.6). This table is the human summary, not the source of truth.

| Repo | URL | Documented commit (full hash) | Head at last freshness check | Stale docs | Owner |
| ---- | --- | ----------------------------- | ---------------------------- | ---------- | ----- |
| <org/repo> | <https://…> | <40-char hash> | <short hash, YYYY-MM-DD> | <0, or count + link to the check output> | <name or team> |

## 3. Components

Each component has a folder under `docs/components/<name>/`.

| Component | Repo / path | Kind | Owner | Docs | Docs status |
| --------- | ----------- | ---- | ----- | ---- | ----------- |
| <name> | <org/repo, path linked> | <service · web app · library · CLI · job · worker> | <name or team> | <link to its getting-started> | <Draft · Verified · Confirmed> |

## 4. How the components connect

A diagram, if it helps (a Mermaid `flowchart LR`, per [`DIAGRAM-GUIDE.md`](../templates/DIAGRAM-GUIDE.md)), then the connections as a table. The table is the diagram's evidence: every edge in the diagram has a row, and every row is cited.

```mermaid
flowchart LR
  a[<component A>] -->|HTTP| b[<component B>]
  b -->|SQL| db[(<datastore>)]
```

| From | To | How | Evidence |
| ---- | -- | --- | -------- |
| <component> | <component> | <HTTP call · event · shared datastore · library · deploy order> | <pinned link> |

## 5. External dependencies

Third-party services, shared infrastructure and other systems outside the docs' scope that components rely on.

| Dependency | Used by | For | Evidence |
| ---------- | ------- | --- | -------- |
| <service> | <components> | <what for> | <pinned link> |

## 6. Who to ask about what

Roles and contacts for questions the docs don't answer. Mark each `(confirmed: …)` once the person has agreed to be listed.

| Topic | Who (role) |
| ----- | ---------- |
| <component or area> | <name, role> |

## 7. Coverage at a glance

In plain language: what is documented, what isn't yet, and what was deliberately left out. The detailed record is the coverage map in `02_INVENTORY.md` §4.

- **Documented:** …
- **Not documented yet:** …
- **Out of scope:** …

## 8. Open questions

| Question | Evidence | For | Status |
| -------- | -------- | --- | ------ |
| … | … | <owner> | open |
