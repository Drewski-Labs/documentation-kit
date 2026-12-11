---
id:        UX-<slug>  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:      screen-inventory
status:    Draft  # Draft → Verified → Confirmed
plan-item: <SYS-A##>
---
<!--
SCREEN INVENTORY TEMPLATE — copy to docs/ux/<slug>.md, one per UI (or per large area of one). Every screen the UI has, how to reach it, and which states it handles: empty, loading, populated, error, success, permission-limited. Built from the routes and components in the code, and checked in the running UI where a probe can do it safely. Screenshots only from synthetic data, never real records.

A LARGE UI CAN BE DONE IN PARTS (see the plan template on splitting). The first part lists EVERY screen in §1 and writes all of §2, so the map is complete from the start. Each part then fills §3–§6 for its screens. The *Detailed in* column says which part covers each screen, and one §3 row marks the screens not yet detailed as "not checked (later item)", so silence never implies completeness. Status stays Draft until the last part.
-->

# Screen Inventory — <UI name>

| Field        | Value |
| ------------ | ----- |
| Status       | Draft · Verified · Confirmed |
| Component    | <the UI component> |
| Code         | <org/repo @ short hash> |
| Checked in   | <code only · running UI via [PROBE-<NN>](../probes/<NN>-<slug>.md)> |
| Reader       | Engineers joining, AI agents |
| Covers       | <screens / routes> · Doesn't cover: <…> |
| Last updated | <YYYY-MM-DD> |

## 1. Screens

| Screen | Route / entry | Purpose | Code | Capability | Detailed in |
| ------ | ------------- | ------- | ---- | ---------- | ----------- |
| <name> | <path> | … | <link> | <link to capabilities/…> | <this item · later item id> (optional: only when done in parts) |

## 2. Navigation

How screens connect: the main navigation, redirects (e.g. after sign-in), and screens reachable only by direct link. A small map helps.

## 3. States per screen

For each screen and state: **handled** (cite where), **not handled** (what actually shows, cited or probed), or **not checked**. "Not handled" is a description of what happens, not a verdict.

| Screen | Empty | Loading | Populated | Error | Success | Permission-limited |
| ------ | ----- | ------- | --------- | ----- | ------- | ------------------ |
| <name> | handled ([link]) | not handled: <what shows> | … | … | … | n/a |
| <screens in later parts> | not checked (<item id>) | not checked | not checked | not checked | not checked | not checked |

## 4. Key flows

The main user flows through these screens, step by step, linking the capability docs for what happens behind each step.

## 5. Inputs and validation

Forms and their validation, as implemented: where it's checked (client, server, both), and the messages shown.

## 6. Accessibility as observed

Facts only: semantic structure, labels, keyboard operability, focus handling, colour-only cues, reduced-motion handling, and the results of any automated scan run as a probe. Scoring against WCAG is the assessment's job.

## 7. Open questions

| Question | Evidence | For | Status |
| -------- | -------- | --- | ------ |
| … | … | <owner> | open |
