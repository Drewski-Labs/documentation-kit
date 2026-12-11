---
id:     DOC-DOMAIN-MODEL  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:   domain-model
status: Draft  # Draft → Verified → Confirmed
---
<!--
DOMAIN MODEL TEMPLATE — copy to docs/06_DOMAIN_MODEL.md. The system's shared language and concepts, recovered from the code: entities, relationships, invariants, lifecycles. Storage-neutral (each component's data-model.md maps it to physical storage). For every invariant, record WHERE it is enforced, or that it isn't: that's the single most useful thing this doc tells a reader. If the target already keeps a maintained domain model (often with this same structure), adopt it section by section (00_WAYS_OF_WORKING.md §4.8): say what each section was checked against, and write only what's missing or out of date.
-->

# Domain Model — <System>

| Field        | Value |
| ------------ | ----- |
| Status       | Draft · Verified · Confirmed |
| Owner        | <name> |
| Reader       | Engineers joining, AI agents |
| Code         | <repo @ short hash, for each repo cited> |
| Covers       | <entities / components> · Doesn't cover: <…> |
| Related      | <**Adopts**, after checking: the target's own domain model, if maintained (§4.8), section by section; or "none"> |
| Last updated | <YYYY-MM-DD> |

## 1. Glossary

The terms people use, and the names the code uses, which often differ. A mismatch between the two is worth a row of its own.

| Term | Meaning | Name in code | Evidence |
| ---- | ------- | ------------ | -------- |
| … | … | <class, table, type> | <link> |

## 2. Entities

### <Entity>

- **Purpose:** … (inferred / confirmed)
- **Key attributes:** …
- **Defined in:** <links: type, class, schema>

| Invariant (what must always hold) | Enforced where | Evidence |
| --------------------------------- | -------------- | -------- |
| … | <code · database constraint · both · not enforced> | <link, or the probe that showed it isn't> |

## 3. Relationships

How entities relate (ownership, one-to-many, references), as observed. A list, or a small Mermaid `erDiagram` with an evidence table below it ([`DIAGRAM-GUIDE.md`](../templates/DIAGRAM-GUIDE.md)), cited.

## 4. Lifecycles

For entities with states: the states, the allowed transitions, and **where each transition happens** in the code.

```mermaid
stateDiagram-v2
  [*] --> StateA
  StateA --> StateB: <trigger>
  StateB --> StateC: <trigger>
```

| Transition | Triggered by | Where | Evidence |
| ---------- | ------------ | ----- | -------- |
| A → B | … | … | <link> |

## 5. Derived vs. stored

Which values are computed on read and which are stored and updated, as observed. A stored value that's also derivable elsewhere is worth noting with both locations.

| Value | Derived or stored | Where | Evidence |
| ----- | ----------------- | ----- | -------- |
| … | … | … | <link> |

## 6. Cross-cutting rules

As observed, each cited:

- **Ownership / tenancy:** how records are scoped to a user, team or tenant.
- **Money and exact quantities:** how they're represented (integer minor units, decimals, floats) and converted.
- **Dates and times:** which values are instants and which are calendar days, and in whose timezone "today" is worked out.
- **Identifiers:** formats and where they're generated.

## 7. Open questions and contradictions

| Question | Evidence | For | Status |
| -------- | -------- | --- | ------ |
| … | … | <owner> | open |
