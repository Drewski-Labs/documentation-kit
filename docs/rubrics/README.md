---
id:     DOC-RUBRICS-INDEX
type:   index
status: Proposed
---
# Assessment rubrics

| Field        | Value |
| ------------ | ----- |
| Status       | Proposed: not yet used on a real system |
| Owner        | DrewskiLabs |
| Reader       | Whoever runs an assessment; owners reading findings |
| Derived from | `baseline-starter` @ `8b598d59ef678411d4782657017a4678cd18b971`: `docs/ARCHITECTURE.md`, `docs/ENGINEERING_STANDARDS.md`, `docs/TESTING_STRATEGY.md`, `docs/SECURITY.md`, `docs/DEPLOYMENT.md` |
| Purpose      | The checklists an assessment scores a system against, and the rules for scoring. Carried as-is into docs repos. |

## The rubrics

| Rubric | Prefix | Covers |
| ------ | ------ | ------ |
| [Architecture](architecture.md) | `ARC-` | Layers, dependency direction, where I/O happens, configuration |
| [Engineering](engineering.md) | `ENG-` | Code conventions, usable end-to-end, UX states, accessibility, observability, delivery practice, opt-in patterns |
| [Testing](testing.md) | `TST-` | Test layers, the gate, what must be tested, test hygiene |
| [Security](security.md) | `SEC-` | Secrets and data, input and output, authentication and authorization, supply chain, privacy |
| [Deployment](deployment.md) | `DEP-` | Identity across resets, artifacts, runtime, backups and restore, operational readiness |

## How to score

The process is in [`00_WAYS_OF_WORKING.md`](../00_WAYS_OF_WORKING.md) §9. In short:

| Result | Meaning |
| ------ | ------- |
| `meets` | The system does what the item asks, with evidence. |
| `partly` | Some components or paths do, others don't. Say which. |
| `doesn't` | It doesn't, with evidence. |
| `n/a` | Doesn't apply, with the reason (each item's *Applies when* column says when). |
| `not checked` | Not assessed this time. **Always listed** in the report, never dropped. |

- **Every result cites evidence:** a descriptive doc in this repo, a pinned code link, or a probe report. A result without evidence is `not checked`.
- **Core items** are scored. **Opt-in items** are patterns the system may reasonably not adopt: record the result, but a `doesn't` on an opt-in item is a note, not a finding.
- **An opt-in pattern can still lead to a core finding.** If not adopting it causes an observed defect (floating-point money that produced a rounding error, say), the finding belongs to the core item the defect breaks, with the opt-in item cited as context.
- **Typical severity** is a starting point for consistency, not a rule. Adjust it to the system and say why.
- **A deliberate choice is an accepted deviation**, recorded as an ADR with the owner's reason, not a finding.

## Item ids

- **Stable for the life of the rubric.** Assessments reference item ids, so comparing two assessments is a matter of matching ids.
- **Never reused.** An item that's dropped is marked *retired* in its table, not deleted, and its id is not given to a new item.
- **Each starter rule is scored in one place only.** Where a rule appears in more than one starter standard, one rubric owns it and the others cross-reference it, so nothing is counted twice.

## Keeping the rubrics in step with the starter

The rubrics record the `baseline-starter` commit they were derived from (above). When the starter's standards change, the kit's drift report flags it. Update the affected items on purpose and bump the recorded commit. Every assessment report names the rubric version it was scored against, so a later change to a rubric never rewrites an earlier report.
