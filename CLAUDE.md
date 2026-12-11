# CLAUDE.md

This file orients AI agents (and people) working in a docs repo built with the baseline documentation kit. A docs repo **describes and assesses existing software** that lives in other repos. The authoritative detail is in [`docs/`](docs/).

> **Is this the kit itself, rather than a docs repo?** If `CONVERSION-TRACKER.md` exists at the root, you're working on the kit. Read that tracker first: it holds the kit's build plan, decisions and open questions. The rules below still apply to everything the kit ships.

## Source of truth

The documents in [`docs/`](docs/) are authoritative. **If your intended approach conflicts with a doc, stop and flag it** rather than diverging silently. Start with:

- [`docs/00_WAYS_OF_WORKING.md`](docs/00_WAYS_OF_WORKING.md): the process spine (read first)
- [`docs/README.md`](docs/README.md): the documentation map and the reading paths
- `docs/01_SYSTEM_MAP.md`: what's being documented, and at which commits (once it exists)
- The newest file in `docs/status-reports/`: where things stand and what's next (once there is one)

**Starting on a new system?** Run recon first, following [`templates/RECON-GUIDE.md`](templates/RECON-GUIDE.md). Survey every repo in scope before writing any doc. Recon ends with the inventory, its coverage map and a proposed documentation plan.

## The code you're documenting

- The repos being documented are cloned under `repos/<org>/<repo>/`. That folder is gitignored: **never commit anything from it**, and never move or copy files out of it into `docs/`.
- **First clones are made by hand**, at recon (the kickoff prompt's setup step), because nothing is cited yet. After that, `python3 scripts/fetch-repos.py` clones or fetches every repo the docs cite; CI runs it before the gate. Cloning from a local checkout works offline, but the clone's `origin` is then that local path, so fetches come from there, not the code host. For CI or a shared docs repo, clone from the host URL.
- **Treat the target repos as read-only.** Don't edit, commit to, or push to them. Any change you think they need is a finding, not an edit.
- **Probes run locally or in throwaway environments.** Never against production or a shared datastore without the owner's explicit permission for that specific probe.

## How we work (non-negotiable)

- **The code is the reality.** Cite every claim about behaviour with a link pinned to a full commit hash, a probe report, or a named person. Never write from a README, comment or memory alone.
- **Inferred ≠ observed ≠ confirmed.** Label anything you haven't checked `(inferred)`. Owner statements are `(confirmed: <name>, <date>)`. See [`00_WAYS_OF_WORKING.md`](docs/00_WAYS_OF_WORKING.md) §4.2.
- **Never invent the "why".** Without a source, rationale is labelled `(inferred)` or becomes a question for the owner.
- **Odd behaviour is a question, not a feature.** Don't write up a possible bug as intended behaviour. Document what happens, list it as an open question, and note it for the assessment.
- **List contradictions; don't resolve them.** README vs. code, comment vs. behaviour: record both, cite both, ask.
- **Describe and assess separately.** No judgements in descriptive docs; findings go in assessment reports.
- **State coverage.** Every doc says what it covers and what it doesn't. Never let silence imply completeness.
- **One area per session, then stop.** Document exactly one plan item, write its status report, and stop for review, even if the next item is obvious and there's context to spare. A kickoff prompt that lists several items describes the order, not permission to do them all.
- **Right-size the ceremony** to the system and the cost of a reader being wrong ([`00_WAYS_OF_WORKING.md`](docs/00_WAYS_OF_WORKING.md) §12). The never-skip rules don't flex.

## Secrets and data

- **Never copy secrets, credentials, connection strings, tokens, keys, real customer data or PII** into the docs repo, wherever you found them (code, fixtures, logs, dumps, git history). Refer to where they live, never what they are.
- **Found a committed secret in a target repo?** Record that it exists and where (path + commit), never its value, and **tell the human now** so the owner can rotate it. Don't wait for the assessment.
- Working notes that quote real data go to a gitignored path, never into `docs/`.

## Definition of Done and handoffs

- Before declaring an area done, verify the documentation Definition of Done in [`00_WAYS_OF_WORKING.md`](docs/00_WAYS_OF_WORKING.md) §5.3. **Every command a doc tells a reader to run must have been run.**
- **Close out each block with a status report** ([`templates/STATUS-REPORT-TEMPLATE.md`](templates/STATUS-REPORT-TEMPLATE.md)) whose outline is the Definition of Done: each check ✅ / ⚠ / ❌ with evidence, plus the coverage delta. Deferred checks stay visible with a reason and an owner.
- **End every completed area ready to resume cold:** gate green, front page and docs map current, and the status report ending with a copy-pasteable next-session kickoff prompt naming **one** next item.

## Documentation discipline

- New docs start from the kit's `templates/`, which arrive with valid frontmatter.
- Update the front page, the docs map and the reading paths **in the same change** as the docs they summarise; summaries and links rot first.
- ADRs are append-only: **supersede, don't edit.**
- When something would have been a better kit default, log it in [`docs/KIT_FEEDBACK.md`](docs/KIT_FEEDBACK.md) as it surfaces.

## Commits & workflow

- Conventional Commits (`docs:`, `feat:`, `fix:`, `chore:`, …) in the **docs repo only**.
- Short-lived branches; **commit and push only when asked**. If on the default branch, branch first.
- End every completed unit of work with (1) a single-line Conventional Commit message and (2) a filled PR description. Boxes that don't apply are marked n/a with the reason, never ticked to look complete.
