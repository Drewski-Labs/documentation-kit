# Origin & lessons

This kit is the sibling of `baseline-starter`, the DrewskiLabs kit for starting *new* projects. It takes the starter's lessons and points them at a different input: **software that already exists**, spread across one or more repositories, whose docs are missing, stale or untrusted.

## Inherited from `baseline-starter`

The starter exists because a project reached a complete, fully tested state and was still scrapped: the process had produced a polished system around assumptions nobody had checked. Its lessons carry over almost unchanged:

| Starter lesson | In this kit |
| -------------- | ----------- |
| **Reality before paper**: look at the real data and integrations before writing the spec. | **The code is the reality**: cite it, run it, probe it, before writing the doc. |
| **Decided ≠ validated**: status labels must separate a decision on paper from one checked against reality. | **Inferred ≠ observed ≠ confirmed**: every claim shows how it's known. |
| **False-certainty docs**: rigour and "Accepted" labels mistaken for correctness. | The same risk, aimed at readers: polished docs describing a system that isn't the one in the repo. |
| **Vertical, not horizontal**: build thin usable slices, never a whole layer at a time. | **Document one area end to end**, never "all the tables, then all the APIs". |
| **Front-load risk.** | **Document the risky areas first**: the most misunderstood, the most expensive to get wrong. |
| **Data in the repo**: confidential data committed early and scrubbed later. | **Secret Echo**: secrets and real data copied from target repos into docs. Guardrails from the first commit. |
| **Unasked-Question Gate**: a gate green over a scope nobody checked. | **Silent Coverage Gap**: docs that cover what was easy to read and never say what was skipped. |

What worked for the starter also carries: resumable status reports, one block per session, pass/fail gates that have been seen to fail, and feeding lessons back to the kit.

## New failure modes, anticipated

Documenting existing code has failure modes of its own. Unlike the starter's lessons, **these come from reasoning about the job, not from a project that failed.** They are the kit's working hypotheses. As the kit is used, [`docs/KIT_FEEDBACK.md`](docs/KIT_FEEDBACK.md) should confirm, revise or retire them. The first trial added one that was **seen in use** rather than anticipated, marked in its row.

| Failure mode | What would go wrong | Guard in the kit |
| ------------ | ------------------- | ---------------- |
| **Fabricated Rationale** | A plausible "why" is written for a decision nobody explained, and readers treat it as history. | Rationale is `(inferred)` unless sourced; unknowns become owner questions. |
| **README Laundering** | An existing README or comment is repeated as fact and contradicts the code. | Existing docs are evidence of intent only; claims are cited to code. |
| **Code Paraphrase** | Docs restate the code, rot on every commit and add nothing. | Document maps, contracts, invariants and intent; link to the code for detail. |
| **Snapshot Without a Timestamp** | Nobody can tell which version a doc describes, or that it's out of date. | Code links pinned to full commits; the freshness check. |
| **Bug-as-Behaviour** | A defect is written up as how the system works, and starts to look deliberate. | Odd behaviour becomes an open question and a candidate finding. |
| **Judging While Describing** | Opinions mixed into descriptive docs make them read as an audit, and readers stop trusting the facts. | Description and assessment are separate documents. |
| **Shadow Docs** | The docs repo rewrites docs the owners already maintain, and the two descriptions drift apart. Added after the first trial, on a system with 217 maintained docs of its own. | An existing-docs strategy per area: adopt (verify and link), supersede or ignore. |
| **Proxy-for-Behaviour Claim** | What a check proves (a health check, a gate step, a validation) is written from its name, comment or config line, and is wrong. **Seen, not anticipated:** in the first trial, a Verified deploy contract said the container health check covered the database; it never reached it. | Spine §5.3: claims about checks need a run or a trace to the code they reach; the deploy-contract template's *How it was checked* column. |

## The one-line takeaway

**Read the code, cite it, label what you inferred, and say what you didn't read.** Almost every failure above comes from writing what sounds right instead of what was checked.
