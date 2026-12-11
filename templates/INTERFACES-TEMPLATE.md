---
id:     DOC-<component>-interfaces  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:   interfaces
status: Draft  # Draft → Verified → Confirmed
plan-item: <SYS-A##>
---
<!--
INTERFACES TEMPLATE — copy to docs/components/<name>/interfaces.md. What the component exposes (HTTP/RPC/GraphQL API, events, CLI, library API) and what it consumes, AS IMPLEMENTED. Where a written spec exists (OpenAPI, a README table), record documented vs. actual per operation. Route tables are good candidates for generation; if generated, say so and regenerate rather than hand-editing.
-->

# Interfaces — <component>

| Field        | Value |
| ------------ | ----- |
| Status       | Draft · Verified · Confirmed |
| Component    | <name> |
| Style        | <REST · RPC · GraphQL · events · CLI · library> |
| Code         | <org/repo @ short hash> |
| Spec         | <link to an existing spec, if any, and how far it matches> |
| Reader       | Engineers joining, AI agents, other teams calling this component |
| Covers       | <operations> · Doesn't cover: <…> |
| Last updated | <YYYY-MM-DD> |

## 1. Conventions as implemented

Each cited:

- **Base path and versioning:** …
- **Authentication and authorization** expected of callers: …
- **Request and response formats, pagination, idempotency:** …
- **Where routes or handlers are registered:** <link>

## 2. Error shape

The error format(s) callers actually receive, cited. Note where operations differ from the common shape.

## 3. Operations

One subsection per operation, or a table for long, regular lists.

### <METHOD /path, command, event or function>

- **Purpose:** …
- **Handler:** <link>
- **Input:** fields and where they're validated (or that they aren't).
- **Output:** …
- **Errors:** …
- **Authz:** what's checked and where.
- **Documented vs. actual:** <matches the spec · differs: how, both cited · no spec>

| Operation | Handler | Auth | Documented vs. actual |
| --------- | ------- | ---- | --------------------- |
| … | <link> | … | … |

## 4. Events and background interfaces

Events published or consumed, queues, scheduled jobs that act as interfaces: name, payload shape, producer and consumers, cited.

## 5. What this component consumes

| Dependency | What's called | Where | Failure handling | Evidence |
| ---------- | ------------- | ----- | ---------------- | -------- |
| <component or third party> | … | … | <timeouts, retries, fallbacks as observed> | <link> |

## 6. Change and compatibility

How changes to these interfaces have been handled so far (versioning, deprecation notices, breaking changes in history), and any policy the owner confirms.

## 7. Open questions and contradictions

| Question | Evidence | For | Status |
| -------- | -------- | --- | ------ |
| … | … | <owner> | open |
