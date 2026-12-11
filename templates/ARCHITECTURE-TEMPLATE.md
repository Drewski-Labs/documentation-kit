---
id:     DOC-ARCHITECTURE  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:   architecture
status: Draft  # Draft → Verified → Confirmed
---
<!--
AS-BUILT ARCHITECTURE TEMPLATE — copy to docs/05_ARCHITECTURE.md. How the system is actually structured, across components: layers, boundaries, dependency direction, where I/O happens, and how a request flows. Uses the layer vocabulary of the architecture rubric (presentation / application / domain / adapters) to DESCRIBE what's there. Whether it matches the rubric is the assessment's job, not this doc's. Every structural claim is cited.
-->

# Architecture (as built) — <System>

| Field        | Value |
| ------------ | ----- |
| Status       | Draft · Verified · Confirmed |
| Owner        | <name> |
| Reader       | Engineers joining, AI agents |
| Code         | <repo @ short hash, for each repo cited> |
| Covers       | <components> · Doesn't cover: <…> |
| Related      | <**Adopts**, after checking: the target's own architecture doc and ADRs, if maintained (§4.8), with what was checked and where they differ; or "none"> |
| Last updated | <YYYY-MM-DD> |

## 1. Overview

One paragraph: the overall shape (a single service, a web app plus API, several services around a shared database, …) and the main technologies, linking [`01_SYSTEM_MAP.md`](01_SYSTEM_MAP.md) for the component list.

## 2. Layers in each component

Where each kind of code lives, using a shared vocabulary so components can be compared. If a component doesn't separate a layer, say where that code actually is ("queries are made directly from route handlers in `<path>`"). That's a description, not a verdict.

| Layer | What it means |
| ----- | ------------- |
| Presentation / interface | UI, CLI, route handlers: renders state, forwards input |
| Application / services | Use-cases and orchestration: calls domain logic and adapters |
| Domain / pure logic | Entities, rules, calculations with no I/O |
| Adapters / data access | Datastores, network, filesystem, clock, environment |

| Component | Layer | Where (linked) | Notes |
| --------- | ----- | -------------- | ----- |
| <name> | <layer> | <paths> | … |

## 3. Dependency direction

Which parts import which, as observed (import statements, a dependency graph tool's output, build config). Note any boundary rules the code enforces (lint rules, module boundaries), with links, and any imports that cross them.

## 4. Where I/O happens

| Kind | Where | Evidence |
| ---- | ----- | -------- |
| Datastore access | … | <link> |
| Outbound network calls | … | … |
| Filesystem | … | … |
| Clock / time | … | … |
| Environment / config | … | … |

## 5. Cross-cutting concerns

Where each is implemented, and whether it's done in one place or several.

| Concern | Where | Evidence |
| ------- | ----- | -------- |
| Authentication | … | <link> |
| Authorization | … | … |
| Tenancy / ownership scoping | … | … |
| Input validation | … | … |
| Error handling and error shape | … | … |
| Logging and correlation | … | … |
| Configuration loading | … | … |

## 6. How a request flows

Trace one or two representative flows end to end (e.g. a typical read, a typical write) through the components and layers, each step cited. A Mermaid `sequenceDiagram` helps if the flow crosses components; the numbered, cited steps below are its evidence ([`DIAGRAM-GUIDE.md`](../templates/DIAGRAM-GUIDE.md)).

1. <step> ([link])
2. …

## 7. Recovered decisions

The structural choices behind this shape.

**If the target repo keeps its own maintained ADRs** ([`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md) §4.8), adopt them: link each one, with where its decision was checked against the code and any difference. Don't re-record them here; that makes Shadow Docs.

| ADR (the target's own) | Decision | Checked in | Differences |
| ---------------------- | -------- | ---------- | ----------- |
| <link> | … | <doc or probe> | <none · what differs> |

**For decisions nobody wrote down**, record each as an ADR in [`adr/`](adr/README.md), with its rationale labelled `(inferred)` until confirmed.

- <ADR-NNNN: title>

## 8. Open questions and contradictions

| Question | Evidence | For | Status |
| -------- | -------- | --- | ------ |
| … | … | <owner> | open |
