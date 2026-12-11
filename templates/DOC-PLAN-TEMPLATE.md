---
id:     DOC-PLAN  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:   doc-plan
status: Living  # the plan of record is never 'done'
---
<!--
DOCUMENTATION PLAN TEMPLATE — copy to docs/03_DOC_PLAN.md. The living plan of record: the ordered list of recon blocks, areas to document, assessments and refreshes, sequenced by risk to readers (docs/00_WAYS_OF_WORKING.md §7). Keep it lean: the re-sequencing log and the done ledger live in the sibling docs/03_DOC_PLAN-HISTORY.md (from DOC-PLAN-HISTORY-TEMPLATE.md). Pairs with status reports, which are point-in-time snapshots.
-->

# Documentation Plan — <System>

| Field        | Value |
| ------------ | ----- |
| Status       | Living |
| Owner        | <name> |
| Reader       | Agents and the people running the documentation |
| Last updated | <YYYY-MM-DD> |
| History      | `03_DOC_PLAN-HISTORY.md` (`DOC-PLAN-HISTORY`): re-sequencing log + done ledger. Make it a link once both files exist. |
| Sources      | [`02_INVENTORY.md`](02_INVENTORY.md) (riskiest misunderstandings, coverage map) |

**Current focus:** one line a cold reader can resume from: the item in flight and what "done" means for it.

---

## 1. How to use this plan

- **The plan of record, kept live.** Update item statuses as work lands. When recon, a probe or an owner changes what matters, re-sequence and log why in the history doc.
- **Ordered by risk to readers, not by layer or ease.** The top of each section is next.
- **Every documentation item is an area**, end to end across the layers it touches, never "all the data models" ([`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md) §5).
- **One item per session**, then a status report and a stop for review.
- **Size an item before starting it.** Compare it with items already done: how many source docs to check, how much code, how many screens or rubric items. If it's several times bigger, **split it before any work starts**:
  - give each part a **new id** (`<SYS>-A12`, not `A10b`), and keep the first part on the original id with a narrowed title;
  - add a **dated note** under the plan table saying why and how it was split, and what happens to items that depended on it;
  - do **only the first part**, and flag the split for the owner's review in the status report;
  - parts that fill one document (a large screen inventory, say) mark what's not yet covered as "not checked (later item)", so the doc never implies completeness.
- **Item status ≠ document status.** The statuses below track the *work*. `Draft`/`Verified`/`Confirmed` track the *docs*.

| Item status | Meaning |
| ----------- | ------- |
| `Planned` | On the plan; not ready to start. |
| `Ready` | Definition of Ready met ([`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md) §5.2). |
| `In progress` | Being worked on now. |
| `Done` | Definition of Done met; status report written. |
| `Deferred` | Consciously pushed later (say why in the history doc). |
| `Dropped` | Cut from scope (say why in the history doc). |

## 2. Sequencing model

The default order ([`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md) §7). Adapt it, but justify deviations in the history doc:

1. **Recon** every repo in scope.
   - **Owner interview** before the first area when the target repo has substantial docs of its own: it sets each area's existing-docs strategy ([`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md) §4.8).
2. **Getting started** for each component, verified by running it.
3. **The risky areas**: the riskiest misunderstandings from the inventory, then the high-stakes areas (auth, money, data ownership and deletion, deployment and recovery).
4. **The remaining areas**, by value to the four readers.
5. **Assessment**, once the areas it scores are documented.
6. **Refreshes**, whenever the freshness check flags an area as stale.

## 3. The id scheme

Every item gets a stable id: **`<SYS>-R##`** (recon), **`<SYS>-A##`** (area, including getting-started and refreshes), **`<SYS>-X##`** (assessment). Replace `<SYS>` with a short system prefix **that the system doesn't already use** for its own ids (search its docs and issues first; the trial system already used `BUD-`, so its plan used `BGT-`). Probes keep their own `PROBE-##` series.

- **The id is a handle, not a position.** Re-sequencing never renames an item; order lives in row order.
- **One counter per kind, never restarted.** A refresh of an area is a new `A##`, with the original in its `Refreshes` column.
- **No dotted ids.** Relationships go in columns, never in the id.

## 4. The plan

### Recon

| Id | Repo(s) | Status | Output | Status report |
| -- | ------- | ------ | ------ | ------------- |
| <SYS>-R01 | <org/repo, …> | Planned | `02_INVENTORY.md` §<n> | — |

### Getting started

| Id | Component | Status | Doc | Probe |
| -- | --------- | ------ | --- | ----- |
| <SYS>-A01 | <component> | Planned | `components/<name>/getting-started.md` | — |

### Areas

| Id | Area | Components | Risk to readers | Why now | Existing docs | Status | Docs |
| -- | ---- | ---------- | --------------- | ------- | ------------- | ------ | ---- |
| <SYS>-A02 | <e.g. authentication> | <components> | High · Med · Low | <inventory §5 item, owner request, …> | <adopt / supersede / ignore: which doc> | Planned | <capability / component docs> |

### Assessments

| Id | Rubrics | Scope | Starts when | Status | Report |
| -- | ------- | ----- | ----------- | ------ | ------ |
| <SYS>-X01 | <all five, or which> | <components / areas> | <the areas it scores are Verified> | Planned | — |

### Refreshes

Added when the freshness check flags an area's docs as stale.

| Id | Refreshes | Cause | Status | Docs |
| -- | --------- | ----- | ------ | ---- |
| <SYS>-A## | <SYS>-A## | <files changed since the cited commit, check date> | Planned | … |

## 5. History

The **re-sequencing log** and the **done ledger** are append-only and live in the sibling `03_DOC_PLAN-HISTORY.md`, from [`DOC-PLAN-HISTORY-TEMPLATE.md`](../templates/DOC-PLAN-HISTORY-TEMPLATE.md). Append there whenever an item moves, is deferred or dropped, or is done.
