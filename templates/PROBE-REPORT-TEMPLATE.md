---
id:        PROBE-<NN>  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:      probe
status:    Open  # Open → Done
plan-item: <SYS-A##>  # the area this probe serves
---
<!--
PROBE REPORT TEMPLATE — copy to docs/probes/<NN>-<slug>.md. A probe is a time-boxed check against the running system when reading the code isn't enough (docs/00_WAYS_OF_WORKING.md §6). It answers ONE question. The probe's code and environment are throwaway; this report is the deliverable. Keep it short. Record shapes, counts and behaviour, never real data values.
-->

# PROBE-<NN>: <one-line question>

| Field       | Value |
| ----------- | ----- |
| Status      | Open · Done |
| Kind        | Getting-started · Behaviour · Configuration · Data shape · Integration · Performance |
| Owner       | <name / agent> |
| Time-box    | <e.g. 1 hour>: state it up front and honour it |
| Date        | <YYYY-MM-DD> |
| Code        | <repo @ full commit hash the probe ran against> |
| Environment | <local · throwaway container · owner-approved shared environment> |
| Serves      | <the doc or claim this probe settles> |

## 1. The question

One falsifiable question. Good ones are sharp:

- "Do the setup steps in the repo's README produce a running service at this commit?"
- "Does the API return 404 or 403 for another tenant's record?"
- "Is the `LEGACY_EXPORT` flag read anywhere at runtime?"

A probe with two questions is two probes.

## 2. Method and environment

How it's answered, against what. **Name the reality source and confirm it holds what you need** before trusting the result: an empty database or a stubbed service validates nothing and still produces a confident report.

**When the question is about a pure function, probe what it's fed.** The code that gathers its inputs (which rows, which account, which dates) is where surprises hide, and the function's own tests can't see it.

**Commands that work everywhere.** Snippets in a report get re-run on other machines and shells:
- Loop over a list with `while read`, not over an unquoted variable; zsh, macOS's default shell, doesn't split one into words.
- Give anything that might hang a time limit that exists on every platform. macOS has no `timeout`; `perl -e 'alarm 60; exec @ARGV' <command>` works on macOS and Linux.

**Safety check** (all must hold before running):

- [ ] Runs locally or in a throwaway environment, **or** the owner has explicitly approved this specific probe against a shared environment: <who, when>.
- [ ] Nothing touches production or a shared datastore without that approval.
- [ ] Read-only against anything shared.
- [ ] No real data will be copied into this report.
- [ ] Everything started is recorded by process id (and port), stopped by id afterwards, and the OS confirms the ports are free again. Leave the machine as you found it, and check that you did: a server that wasn't really stopped answers the next run with stale data.

## 3. Findings

What actually happened. Paste real commands and the relevant shape of their output (redacted), real counts, real error messages. Keep facts apart from interpretation.

### Confirmed
- Claims that held. These move from `(inferred)` to observed, citing this report.

### Invalidated
- Claims that were wrong: in existing docs, in a draft, in an owner's account. These are why we probe.

### Surprises
- New questions this raised (each may need its own probe or an owner question).

## 4. What the docs now say

| Doc | Claim | Before | After |
| --- | ----- | ------ | ----- |
| <link> | … | `(inferred)` · absent · wrong | observed (this probe) · corrected · open question |

## 5. Candidate findings

Anything that looked wrong, for the assessment (not for the descriptive docs).

- …

## 6. Follow-ups

- [ ] <further probes, owner questions, doc updates>
