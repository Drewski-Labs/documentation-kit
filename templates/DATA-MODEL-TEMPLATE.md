---
id:     DOC-<component>-data-model  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:   data-model
status: Draft  # Draft → Verified → Confirmed
plan-item: <SYS-A##>
---
<!--
DATA MODEL TEMPLATE — copy to docs/components/<name>/data-model.md, for a component that owns a datastore. The physical model as it actually is: where the schema is defined, what's in it, and where the definitions disagree. Schema tables are good candidates for generation from migrations or the ORM; if generated, say so and regenerate rather than hand-editing. Never quote real data; shapes only.
-->

# Data Model — <component>

| Field        | Value |
| ------------ | ----- |
| Status       | Draft · Verified · Confirmed |
| Component    | <name> |
| Datastore    | <engine and version, cited> |
| Code         | <org/repo @ short hash> |
| Reader       | Engineers joining, AI agents |
| Covers       | <tables / collections> · Doesn't cover: <…> |
| Last updated | <YYYY-MM-DD> |

## 1. Source of truth

Where the schema is defined, and whether the definitions agree.

| Definition | Where | Evidence |
| ---------- | ----- | -------- |
| Migrations | <path> | <link to latest migration> |
| ORM models / schema files | <path> | … |
| Live schema | <inspected by probe? which environment?> | <probe link, or "not inspected"> |

**Drift observed:** <differences between the definitions above, each cited, or "none found" with what was compared>.

## 2. Overview

How the domain entities ([`06_DOMAIN_MODEL.md`](../../06_DOMAIN_MODEL.md)) map to storage, and any denormalised or read-model tables.

## 3. Tables / collections

### <name>

- **Represents:** <domain entity>
- **Defined in:** <link>
- **Keys:** primary key; unique keys.
- **Indexes:** each with the queries it appears to serve (inferred unless cited to the query).
- **Constraints:** foreign keys with on-delete behaviour, checks, uniqueness.

| Field | Type | Null | Notes |
| ----- | ---- | ---- | ----- |
| … | … | … | <units, representation, sensitive (PII / secret)?> |

## 4. Relationships and integrity

Cross-table rules (cascade, restrict, set null) as defined, and any integrity the application maintains instead of the database, cited.

## 5. Migrations

The migration tool and approach, how migrations run (at startup, a separate step, by hand), and notable history (large rewrites, data migrations), cited.

## 6. Seeds and fixtures

What seed and fixture data exists and how it's generated. Shapes only. Realistic-looking personal data in fixtures is recorded as a location in the inventory's sensitive-material section, never quoted.

## 7. Sensitive data

Which fields hold personal, financial or secret data, by name and location only. Retention and deletion behaviour as observed, cited.

## 8. Open questions and contradictions

| Question | Evidence | For | Status |
| -------- | -------- | --- | ------ |
| … | … | <owner> | open |
