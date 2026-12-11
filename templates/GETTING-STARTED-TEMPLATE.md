---
id:     DOC-<component>-getting-started  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:   getting-started
status: Draft  # Draft → Verified → Confirmed
plan-item: <SYS-A##>
---
<!--
GETTING STARTED TEMPLATE — copy to docs/components/<name>/getting-started.md, one per component. How to set up, run and test the component, VERIFIED BY RUNNING IT (docs/00_WAYS_OF_WORKING.md §6: every getting-started doc is probed). A command nobody ran doesn't go in as an instruction; it goes in §8 as an open question. Usually the first area documented for each component, because every later probe runs through it.
-->

# Getting Started — <component>

| Field        | Value |
| ------------ | ----- |
| Status       | Draft · Verified · Confirmed |
| Component    | <name>: <one line on what it is> |
| Code         | <org/repo @ full commit hash>, path <path> |
| Reader       | Engineers joining, AI agents |
| Covers       | <local setup, run, test> · Doesn't cover: <deployment (see deploy contract), production config, …> |
| Verified     | <YYYY-MM-DD> on <OS, architecture, key tool versions>, by [PROBE-<NN>](../../probes/<NN>-<slug>.md) |
| Last updated | <YYYY-MM-DD> |

## 1. What this component is

One paragraph, and where it sits in the system ([`01_SYSTEM_MAP.md`](../../01_SYSTEM_MAP.md)).

## 2. Prerequisites

| Tool | Version | Evidence |
| ---- | ------- | -------- |
| <runtime> | <version> | <pinned link to the version file or manifest> |
| <database, container runtime, …> | … | … |

**Access needed** (what, from whom; never the credentials themselves): …

## 3. Setup

Numbered steps, each with the exact command and what success looks like. Every step was run during verification.

1. Clone and check out the documented commit:
   ```sh
   <command>
   ```
2. Install dependencies:
   ```sh
   <command>
   ```
   ✅ Ran on <date>: <one-line result, e.g. "installed in ~40 s, no errors">.

## 4. Local configuration

The settings needed to run locally: **names and where values come from, never the values**.

| Setting | Required | Local value comes from | Evidence |
| ------- | -------- | ---------------------- | -------- |
| `<ENV_VAR>` | yes · no | <example file · default in code · ask the owner · local service> | <pinned link to where it's read> |

## 5. Run

```sh
<command>
```

**What "running" looks like:** <port, health URL and what it returns, a log line>.

## 6. Test

```sh
<command>
```

**At the documented commit:** <n passed, n failed, n skipped, duration>. State what happened, without judging it; failures that look like problems go to the status report as candidate findings.

**By runtime version.** Results can differ by version, so record them on **the version CI uses**, and list any others you tried:

| Runtime version | CI uses it? | Result | Evidence |
| --------------- | ----------- | ------ | -------- |
| <e.g. Node 20.x> | yes | <all passed> | [PROBE-<NN>](../../probes/<NN>-<slug>.md) |
| <e.g. Node 24.x> | no | <n failed: what> | [PROBE-<NN>](../../probes/<NN>-<slug>.md) |

## 7. Differences from the repo's own instructions

Where the repo's README or scripts said one thing and what actually worked was another. Both sides cited. Delete if there were none, and say so in the status report.

| Repo says | What actually worked | Evidence |
| --------- | -------------------- | -------- |
| <claim, linked> | … | <probe link> |

## 8. Problems seen and open questions

Only problems actually hit during verification (or confirmed by an owner), each with cause and fix. Anything unresolved is an open question.

| Problem or question | Cause / evidence | Fix or status |
| ------------------- | ---------------- | ------------- |
| … | … | … |

## 9. Where to go next

- How it's built: `05_ARCHITECTURE.md`
- What it exposes: this component's `interfaces.md`
- The capabilities it takes part in: `capabilities/`
