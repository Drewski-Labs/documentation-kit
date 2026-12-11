---
id:     DOC-KIT-FEEDBACK
type:   feedback-log
status: Living
---
<!--
KIT FEEDBACK — a running log of improvements to the *baseline documentation kit*, discovered while documenting THIS system. Feedback from the docs repo to the kit. Carry this stub into every docs repo; append a row as each lesson surfaces. At a later kit pass, each row becomes a concrete change to the kit. See 00_WAYS_OF_WORKING.md §10.
-->

# Kit feedback — improvements discovered while documenting <System>

| Field   | Value |
| ------- | ----- |
| Status  | Living |
| Owner   | <name> |
| Reader  | Whoever maintains the kit |
| Purpose | Capture kit improvements found while documenting a real system, for a later kit pass. |
| Related | [`ORIGIN.md`](../ORIGIN.md) (the kit's founding lessons and anticipated failure modes) |

## How to use this

Each row is something **the kit itself** should change so the next docs repo doesn't hit it, not a fix scoped to this system. Add it **as it surfaces**; capturing it later is how lessons get lost.

Good candidates:

- **A template section that was missing, or never used.**
- **A convention that was hard to follow**: citation format, confidence labels, the coverage map, the id scheme.
- **A gate check that was missing, noisy, or green over something it should have caught.**
- **A recon or interview step that would have saved time if done earlier.**
- **Something that belongs upstream** in `baseline-starter` too (the shared docs gate, the status ladder, the standards behind the rubrics). Mark it `upstream` in the Source column.

## Open items

| # | Priority | Kit improvement | Source | Recommendation |
| - | -------- | --------------- | ------ | -------------- |
| K1 | … | … | … | … |

## Anticipated failure modes: seen or not?

The spine's anti-patterns ([`00_WAYS_OF_WORKING.md`](00_WAYS_OF_WORKING.md) §11) and [`ORIGIN.md`](../ORIGIN.md) name failure modes the kit was designed against **before any system had been documented with it**. Record here whether each actually showed up, so a kit pass can confirm, revise or retire it.

| Failure mode | Seen? | Where / how | Did the kit's guard work? |
| ------------ | ----- | ----------- | ------------------------- |
| Fabricated Rationale | not yet | | |
| README Laundering | not yet | | |
| Code Paraphrase | not yet | | |
| Silent Coverage Gap | not yet | | |
| Snapshot Without a Timestamp | not yet | | |
| Bug-as-Behaviour | not yet | | |
| Secret Echo | not yet | | |
| Judging While Describing | not yet | | |
| Shadow Docs | not yet | | |

## Notes for the kit pass

- **Port in reviewed clusters**, not one big change, stopping for review between them. Re-run the docs gate at each boundary.
- **Close the pass against each row's state**, not an id range: a row amended after its pass closes is otherwise silently skipped.
- **Apply each new convention to the kit itself in the same change**, templates included. A rule the templates don't follow ships pre-broken.
- **Keep this file's tables well-formed**: rows appended without a header row render as garbage.
