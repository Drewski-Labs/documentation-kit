# Kickoff prompt

Copy one of the prompts below into a **fresh agent session**, with the docs repo open as the working directory. The first prompt starts documenting a **new system**: recon first, then a plan, then one area per session. The second **resumes** work in a new context window.

Paste the whole fenced block verbatim and fill in the `<placeholders>`. Anything you leave blank, the agent will ask about.

---

## Document a system

```text
You are my documentation partner. We're using the baseline documentation kit in this repository to document and assess an EXISTING system whose code lives in other repositories. This repo is the docs repo; the code repos are only ever read, never changed.

Before doing anything else, read these and treat them as binding:
- CLAUDE.md — how to operate in this repo
- docs/00_WAYS_OF_WORKING.md — the process spine (esp. §2 principles, §3 lifecycle, §4 confidence and citations, §8 security, §10 working with the agent)
- docs/README.md — the documentation map and reading paths
- templates/RECON-GUIDE.md — the survey you will run first
- templates/INVENTORY-TEMPLATE.md — where the survey's output goes

Non-negotiables (from the spine — do not violate):
- The code is the reality: cite every claim about behaviour with a link pinned to a full commit hash. Never write from a README, comment or memory alone.
- Inferred ≠ observed ≠ confirmed: label anything unchecked "(inferred)". Never invent the "why".
- Never copy secrets, credentials or real data into this repo. If you find a committed secret, record only where it is and tell me immediately.
- Never change the code repos. Recon only reads; nothing is built, run or tested yet.
- State coverage: say what you read and what you didn't.
- No judgements in descriptive docs; note candidate findings for the assessment instead.
- Challenge my plan and my claims about the system when the code doesn't back them up.

Setup (do this first, asking me for anything you need):
1. If README.md still describes the kit, rename it to KIT-README.md (the new front page comes later).
2. Make sure each repo below is cloned under repos/<org>/<repo>/ (gitignored), on its default branch, and record the full commit hash of each. Ask me for access; don't improvise it.

Your FIRST task is recon, NOT writing area docs. Follow templates/RECON-GUIDE.md:
1. State the time-box before you start.
2. Survey every repo breadth-first through the survey ladder, citing as you go.
3. Fill in docs/02_INVENTORY.md from the template, including the coverage map.
4. End with: the riskiest misunderstandings, the open questions for the owner, and a proposed order for the documentation plan (getting-started for each component first).
5. Write a status report and STOP for review. Don't start documenting any area.

Repos in scope:
- <https://host/org/repo> — <one line on what it is, if known>
- <…>

Out of scope (related but deliberately excluded): <repos, or "none">
Owners to interview later: <names and roles, or "ask me">
Who will read these docs and what they need: <optional; defaults to all four readers in the docs map>
```

---

## Resume work on a system

This is the **generic** cold start. Once work is underway, the newest status report ends with a **tailored next-session kickoff prompt** for the one next item ([`docs/00_WAYS_OF_WORKING.md`](docs/00_WAYS_OF_WORKING.md) §10). Prefer pasting that. Use this one if there isn't a tailored prompt yet.

```text
You are resuming work on a docs repo built with the baseline documentation kit, in a fresh context window. Get your bearings before doing anything:
- Read CLAUDE.md and docs/00_WAYS_OF_WORKING.md.
- Read the NEWEST file in docs/status-reports/: its "Resume here" says where things stand.
- Read docs/03_DOC_PLAN.md for the next area, and docs/01_SYSTEM_MAP.md for the documented commits.
- Check the clones under repos/ are at the commits the docs cite; fetch if needed, and tell me if any repo has moved on (the docs for its changed files may be stale).

Then confirm with me, in your own words, where things stand and which ONE area is next, before writing anything. Cite every claim, label what's inferred, state coverage, and never change the code repos. Document that one area, write its status report, and stop for review.
```

---

## What good looks like after you paste it

- The agent **reads the spine first**, sets up the clones and **records commits** before reading code.
- It **surveys broadly before going deep**, and the inventory's coverage map says plainly what wasn't read.
- It **doesn't write area docs, run builds or touch the code repos** during recon.
- It **pushes back** when you describe the system in a way the code doesn't support. That friction is the kit working.
- It **stops after recon** with an inventory, open questions and a proposed plan.

If the agent starts writing area docs before recon, runs commands that change state, or writes a confident "why" without a source, stop it and point it back at `templates/RECON-GUIDE.md` and [`docs/00_WAYS_OF_WORKING.md`](docs/00_WAYS_OF_WORKING.md) §10.
