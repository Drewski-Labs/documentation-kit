<!--
DIAGRAM GUIDE — carry as-is. When a doc should carry a diagram, which kind, and how to keep it as sourced as the prose around it. Mermaid first, Excalidraw by exception. Read, not filled in. See docs/00_WAYS_OF_WORKING.md §4.3.
-->

# Diagram Guide — flowcharts, UML and architecture pictures

| Field   | Value |
| ------- | ----- |
| Status  | Proposed |
| Owner   | DrewskiLabs |
| Reader  | Agents and people adding a diagram to any doc |
| Purpose | Which diagram fits which doc, how to draw it, and how to cite it so it can't carry unsourced claims. |

A diagram is a **set of claims**. Every box says "this exists", every arrow says "A calls B" or "X owns Y". So a diagram follows the same rules as prose: *the code is the reality*, every claim is cited, and anything unchecked is `(inferred)` ([`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §4.2–§4.3). Pictures are where unsourced claims hide most easily, because nobody reviews an arrow the way they review a sentence.

This guide is **carried as-is** and **read, not filled in**.

---

## 1. When a diagram earns its place

Draw one when the **shape** is the point and a table can't show it at a glance:

- a flow that crosses three or more components or layers;
- a set of relationships with fan-out (one-to-many, shared datastores, several callers);
- a lifecycle with branches or loops;
- a boundary picture: what's inside the system, what's outside, and what crosses.

Don't draw one when:

- **The evidence table already says it.** Two components and one connection need a table row, not a picture.
- **It would restate the code.** A class diagram of every field is *Code Paraphrase* ([`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §11): it rots on every commit and adds nothing. Draw the parts a reader needs to orient, not everything there is.
- **You haven't read the code it depicts.** A diagram drawn from a README is *README Laundering* with boxes.

Diagrams are optional everywhere. No template requires one.

## 2. Choosing the format

**Mermaid is the default.** It lives in the doc as text, renders inline on GitHub and GitLab, diffs cleanly in review, and an agent can write it reliably. Where the host doesn't render it, the source is still readable, and the evidence table (§3) carries the claims either way.

**Excalidraw is the exception**, for pictures whose meaning is in the *layout*, not just the graph: a system-context or landscape picture with freeform grouping, a deployment picture showing hosts and networks, anything Mermaid's auto-layout makes unreadable. See §5.

| What you're showing | Use | Mermaid type | Typical home |
| ------------------- | --- | ------------ | ------------ |
| How components connect | Mermaid | `flowchart LR` | `01_SYSTEM_MAP` §4 |
| Layers and boundaries, dependency direction | Mermaid | `flowchart TB` with `subgraph` per layer | `05_ARCHITECTURE` |
| A request flowing through components (UML sequence) | Mermaid | `sequenceDiagram` | `05_ARCHITECTURE` §6, `capabilities/` |
| Entity relationships | Mermaid | `erDiagram` (or `classDiagram` when behaviour matters) | `06_DOMAIN_MODEL` §3, `components/<name>/data-model` |
| States and transitions (UML state) | Mermaid | `stateDiagram-v2` | `06_DOMAIN_MODEL` §4 |
| A user or process flow with decisions | Mermaid | `flowchart TD` | `capabilities/`, `ux/` |
| Deployment topology (hosts, networks, stores) | Mermaid if it's a graph; Excalidraw if placement matters | `flowchart` with `subgraph` per host | `components/<name>/deploy-contract`, `07_OPERATIONS` |
| System context or landscape, freeform | Excalidraw | — | `01_SYSTEM_MAP`, `04_PRODUCT_OVERVIEW` |

UML component and deployment diagrams have no dedicated Mermaid type: draw them as a `flowchart` with `subgraph` groups. Avoid Mermaid's experimental diagram types (C4 among them): renderers disagree on them.

## 3. The rule: every diagram has an evidence table

Directly below every diagram, Mermaid or Excalidraw, put an **evidence table**: one row per edge, relationship or transition the diagram shows, each with a pinned link, a probe link or a confidence label.

- **The table is the source; the diagram is a view of it.** Every edge in the diagram has a row, and every row is in the diagram. Nothing appears only in the picture.
- **Citations go in the table, never in the diagram.** The docs gate skips fenced code blocks, so a link inside a Mermaid block is never checked, and an Excalidraw image can't be checked at all. Don't use Mermaid `click` links as citations.
- **Mark unchecked edges in both places.** In a flowchart, draw them dashed (`-.->`) and say so in a one-line legend. Other types already give dashed lines a meaning (replies in a sequence diagram, non-identifying relationships in an ER diagram), so there, end the edge's label with `?` and say so in the legend. In the table, label the row `(inferred)`.
- **Boxes need evidence too** when their existence isn't already cited elsewhere in the doc: add a row with *To* left as `—`.

The evidence table is what the gate checks (links, pinned commits, labels), what the sourcing report counts, and what the freshness report flags when cited code moves. A diagram whose table goes stale is stale, so update both in the same change.

### Example (system map §4)

```mermaid
flowchart LR
  web[Web app] -->|HTTP JSON| api[API]
  api -->|SQL| db[(Postgres)]
  api -.->|enqueue| worker[Worker]
```

*Dashed: not yet checked against the code.*

| From | To | How | Evidence |
| ---- | -- | --- | -------- |
| Web app | API | HTTP JSON | <pinned link to the client call> |
| API | Postgres | SQL | <pinned link to the connection setup> |
| API | Worker | enqueue | (inferred) from the queue name in config; not traced |

## 4. Mermaid conventions

- **Names match the doc.** Node labels use the same component, layer and entity names as the surrounding prose and the system map. Node ids are short and stable (`api`, `db`), so a diff shows real changes.
- **Labels say what, not where.** `HTTP JSON`, not `src/client/api.ts`. Paths belong in the evidence table's links.
- **Small.** About 15 nodes at most. If it needs more, split by component or by flow, or the diagram is showing too much (§1).
- **No meaning in colour alone.** Leave styling out. If something must stand out, say it in the label or the legend.
- **One direction per diagram.** `LR` for connections, `TB` for layers, so diagrams of the same kind read alike across the repo.
- **No values.** Hostnames, ports, connection strings, real ids and sample data stay out, just as in prose (*Secret Echo*, [`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §8). Name the config key, never its value.
- **Sequence diagrams show one flow.** One representative path through the system (the happy path, or the failure case you're documenting), not every branch. Use `alt`/`opt` only for branches the doc actually discusses.

## 5. Excalidraw, by exception

Use it only when §2 says so. The rules of §3 still apply in full.

- **Commit an editable SVG.** Export from Excalidraw as SVG with **Embed scene** turned on, so the one file is both what readers see and what the next editor reopens. Name it `<doc-id>-<slug>.excalidraw.svg` (lower case, e.g. `doc-system-map-context.excalidraw.svg`) and keep it in `docs/diagrams/`.
- **Embed it as an image** with alt text that says what it shows, e.g. *System context: the three components and the two external services they call*: `![<what it shows>](diagrams/<doc-id>-<slug>.excalidraw.svg)` from a doc in `docs/`. Adjust the relative path to where the doc lives (`../../diagrams/…` from `components/<name>/`).
- **Evidence table directly below**, exactly as in §3. In review the image isn't diffable, so the table is what the reviewer checks.
- **Editing** means reopening the `.excalidraw.svg` in Excalidraw, changing it, and re-exporting over the same file, with the table updated in the same change.
- **A Mermaid starting point is fine.** If the picture began as a Mermaid diagram, Excalidraw can import Mermaid and you can rearrange from there. The committed artefact is still the SVG.
- **Nothing else in `docs/diagrams/`.** No PNG copies, no loose `.excalidraw` JSON: one file per diagram, or the copies drift apart.

## 6. Checklist before the doc is done

- [ ] The diagram earns its place (§1), and its format follows §2.
- [ ] An evidence table sits directly below it, with one row per edge, relationship or transition, and nothing in the picture is missing from the table.
- [ ] Unchecked edges are dashed in the diagram and `(inferred)` in the table.
- [ ] No citations, values or secrets inside the diagram.
- [ ] Names match the prose and the system map.
- [ ] Mermaid: it renders (preview it on the host, or in an editor that renders Mermaid). Excalidraw: the SVG has the scene embedded and opens back in Excalidraw.
- [ ] The docs gate passes, which checks the table.
