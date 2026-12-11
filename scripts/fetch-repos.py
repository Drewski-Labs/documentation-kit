#!/usr/bin/env python3
"""Clone or update every repo this docs repo cites, into repos/. Python 3 stdlib only.

    python3 scripts/fetch-repos.py          # from the repo root

The list of repos is not kept anywhere by hand: it is read from the code citations in the docs
(the same links the docs gate verifies), so it can't drift from what the docs actually cite.
A repo that isn't cloned yet is cloned without a checkout (the gate reads commits, not a working
tree); one that is cloned is fetched, and its origin/HEAD refreshed for the freshness report.

This only ever clones and fetches. It never pushes, commits or changes the documented repos.
Private repos need git credentials (locally, your own; in CI, a token, see
.github/workflows/gate.yml). A repo that can't be cloned or fetched stops the run with git's
error: it is never silently skipped.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("check_docs", Path(__file__).parent / "check-docs.py")
cd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cd)


def cited_repos(root: Path) -> set[tuple[str, str, str]]:
    """(scheme, host, repo) for every repo cited by a code link in the docs."""
    found: set[tuple[str, str, str]] = set()
    for path in root.rglob("*.md"):
        if set(path.relative_to(root).parts) & cd.SKIP_DIRS:
            continue
        for _, line in cd.code_lines(path.read_text()):
            for m in cd.LINK.finditer(line):
                parts = cd.code_link_parts(m.group(1))
                if parts and not parts["escapes"]:
                    found.add((parts["scheme"], parts["host"], parts["repo"]))
    return found


def run(*args: str) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(["git", *args], capture_output=True, text=True)
    except FileNotFoundError:
        sys.exit("fetch-repos: git is not installed.")


def sync(root: Path, scheme: str, host: str, repo: str) -> str:
    """Clone the repo into repos/<repo> if it's missing, otherwise fetch it. Returns what it did."""
    clone = root / cd.CLONES_DIR / repo
    url = f"{scheme}://{host}/{repo}"
    if (clone / ".git").exists():
        steps = [("-C", str(clone), "fetch", "--prune", "--quiet", "origin"),
                 ("-C", str(clone), "remote", "set-head", "origin", "--auto")]
        action = "fetched"
    else:
        clone.parent.mkdir(parents=True, exist_ok=True)
        steps = [("clone", "--quiet", "--no-checkout", url, str(clone))]
        action = "cloned"
    for step in steps:
        out = run(*step)
        if out.returncode != 0:
            sys.exit(f"fetch-repos: `git {' '.join(step[:4])} …` failed for {url}:\n{out.stderr.strip()}")
    return action


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    repos = sorted(cited_repos(root))
    print(f"fetch-repos: {len(repos)} repo(s) cited")
    for scheme, host, repo in repos:
        print(f"  {cd.CLONES_DIR}/{repo}: {sync(root, scheme, host, repo)} from {scheme}://{host}/{repo}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
