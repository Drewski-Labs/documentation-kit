# Contributing

This kit assumes a **person + AI-agent pair** documenting software that lives in other repos. The authoritative rules are in [`docs/`](docs/); this page is the short front door. **If your intended approach conflicts with a doc, stop and reconcile it there first. Don't diverge silently.**

## Start here

1. Read the process spine: [`docs/00_WAYS_OF_WORKING.md`](docs/00_WAYS_OF_WORKING.md).
2. Find your reading path in the docs map: [`docs/README.md`](docs/README.md).
3. Agent operating guide: [`CLAUDE.md`](CLAUDE.md).
4. **New system?** Run recon first ([`templates/RECON-GUIDE.md`](templates/RECON-GUIDE.md)). It produces the inventory, a coverage map and a proposed documentation plan before any doc is written.

## How we work (the short version)

- **The code is the reality.** Cite behaviour with links pinned to a full commit hash.
- **Inferred ≠ observed ≠ confirmed.** Label what you haven't checked; never invent the "why".
- **Describe and assess separately.** No judgements in descriptive docs.
- **State coverage.** Say what each doc covers and what it doesn't.
- **Never copy secrets or real data**, and never change the repos you're documenting.

## Before you open a PR

- **Definition of Done:** every box in [`docs/00_WAYS_OF_WORKING.md`](docs/00_WAYS_OF_WORKING.md) §5.3. The [PR template](.github/PULL_REQUEST_TEMPLATE.md) mirrors it.
- **The docs gate is green:** `python3 scripts/fetch-repos.py`, then `python3 scripts/check-docs.py`. Doc links resolve, code links are pinned and resolve in the local clones, labels are well-formed; read its sourcing and freshness reports. CI runs the same steps ([`.github/workflows/gate.yml`](.github/workflows/gate.yml)).
- **Summaries in the same change:** the front page, docs map and reading paths move with the docs they summarise.
- **ADRs are append-only:** supersede, don't edit.

## Commits & branches

- **Conventional Commits:** `docs:` · `feat:` · `fix:` · `chore:` · `refactor:` · `test:`.
- **Short-lived branches** off the default branch. If you're on the default branch, branch first.
