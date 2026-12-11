---
id:     DOC-PLAN-HISTORY  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:   doc-plan-history
status: Append-only  # never rewritten, only added to
---
<!--
DOCUMENTATION PLAN HISTORY TEMPLATE — copy to docs/03_DOC_PLAN-HISTORY.md, as the append-only sibling of docs/03_DOC_PLAN.md. Split out so the history can grow indefinitely without bloating the plan. Cross-linked by item id.
-->

# Documentation Plan History — <System>

| Field  | Value |
| ------ | ----- |
| Status | Append-only |
| Owner  | <name> |
| Reader | Agents and the people running the documentation |
| Plan   | `03_DOC_PLAN.md` (`DOC-PLAN`): the living plan this history belongs to. Make it a link once both files exist. |

Never edit past entries; append a new one. This doc only grows.

## 1. Re-sequencing log

Why the order changed. Append an entry whenever recon, a probe, an owner answer or the freshness check moves, adds, defers or drops an item.

| Date | Change | Trigger | Effect on the plan |
| ---- | ------ | ------- | ------------------ |
| <YYYY-MM-DD> | … | <inventory item · probe link · owner interview · freshness check> | … |

## 2. Done ledger

Completed items, newest first. The commit column records exactly which code each item's docs describe.

| Id | Item | Done | Documented at | Status report |
| -- | ---- | ---- | ------------- | ------------- |
| … | … | <YYYY-MM-DD> | <repo @ short hash, …> | <link> |
