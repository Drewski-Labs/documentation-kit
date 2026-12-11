---
id:        CAP-<slug>  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:      capability
status:    Draft  # Draft → Verified → Confirmed
plan-item: <SYS-A##>
---
<!--
CAPABILITY TEMPLATE — copy to docs/capabilities/<slug>.md. One thing the system does for someone (e.g. "invoice export", "password reset"), documented end to end across every component and layer it touches: what it does today, where it lives, the rules it follows, and which tests pin which behaviour. This is the main unit of a documented area. Behaviour is stated as observed and cited, to code, a test or a probe; intent is labelled. Pair with a screen inventory (ux/) when the capability has a UI.
-->

# Capability — <name>

| Field        | Value |
| ------------ | ----- |
| Status       | Draft · Verified · Confirmed |
| Components   | <which components take part> |
| Code         | <repo @ short hash, for each repo cited> |
| Reader       | Engineers joining, AI agents; §1 is for stakeholders too |
| Covers       | <the paths through this capability documented here> · Doesn't cover: <…> |
| Related      | <screen inventory · data models · interfaces · ADRs> |
| Last updated | <YYYY-MM-DD> |

## 1. What it does

A few plain sentences: what the capability achieves and for whom.

## 2. Entry points

| How it's triggered | By whom | Where | Evidence |
| ------------------ | ------- | ----- | -------- |
| <UI action · API call · CLI · scheduled job · event> | <user role · system> | <component> | <link> |

## 3. How it works

The main path, step by step across components and layers, each step cited. Then the notable branches.

1. <step> ([link])
2. …

## 4. Behaviour

Observed behaviour as testable statements, each with its evidence. This replaces the starter's acceptance criteria: it describes what *is*, not what should be.

| Given | When | Then | Evidence | Pinned by a test? |
| ----- | ---- | ---- | -------- | ----------------- |
| … | … | … | <code link · probe link> | <test link · no> |

## 5. Rules and invariants

Business rules this capability applies, and where each is enforced.

| Rule | Enforced where | Evidence |
| ---- | -------------- | -------- |
| … | <code · database · UI only · not enforced> | <link> |

## 6. Data touched

Entities and tables read or written, linking the domain model and the relevant data models.

## 7. Edge cases and errors

| Scenario | What happens | Evidence |
| -------- | ------------ | -------- |
| <invalid input · missing permission · dependency down · …> | … | <link> |

## 8. Configuration and flags

Settings and feature flags that change this capability's behaviour, by name, with where they're read.

## 9. Tests

Which tests exercise this capability, and which behaviours in §4 have no test. Stated as fact; whether that's acceptable is for the assessment.

## 10. Open questions and contradictions

| Question | Evidence | For | Status |
| -------- | -------- | --- | ------ |
| … | … | <owner> | open |
