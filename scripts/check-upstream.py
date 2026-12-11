#!/usr/bin/env python3
"""Drift report: which baseline-starter files this kit came from have changed since. Kit-only.

    python3 scripts/check-upstream.py --starter <path to a baseline-starter checkout>

Reads UPSTREAM.md (CONVERSION-TRACKER.md §6.5): for each row, the starter source file(s) and the
starter commit the kit piece was taken at or last reconciled against. Reports every source that
changed between that commit and the checkout's HEAD, with the commits, so upstream changes are
pulled in on purpose rather than missed. Changes listed under "Declined upstream changes" are
not reported again, unless the source has changed since the declined commit.

REPORT ONLY: exit 0 whatever has drifted. It stops with an error (exit 2 from argparse, or a
message) only when it can't do its job: no such checkout, or a recorded commit that isn't in it.
Read-only against the starter. Python 3 stdlib only.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

TICKED = re.compile(r"`([^`]+)`")


def parse_manifest(text: str) -> tuple[list[dict], set[tuple[str, str]]]:
    """Rows of the Manifest table, and (source path, commit) pairs from the Declined table."""
    rows: list[dict] = []
    declined: set[tuple[str, str]] = set()
    section = None
    for line in text.split("\n"):
        if line.startswith("## "):
            section = line[3:].strip().lower()
            continue
        if not line.startswith("| `"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if section == "manifest":
            commit = TICKED.findall(cells[2])
            rows.append({"kit": TICKED.findall(cells[0])[0], "sources": TICKED.findall(cells[1]),
                         "commit": commit[0] if commit else ""})
        elif section == "declined upstream changes":
            source, commit = TICKED.findall(cells[0]), TICKED.findall(cells[1])
            if source and commit:
                declined.add((source[0], commit[0]))
    return rows, declined


def git(starter: Path, *args: str) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(["git", "-C", str(starter), *args], capture_output=True, text=True)
    except FileNotFoundError:
        sys.exit("check-upstream: git is not installed.")


def is_declined(source: str, latest: str, declined: set[tuple[str, str]]) -> bool:
    return any(src == source and (latest.startswith(c) or c.startswith(latest)) for src, c in declined)


def drift(starter: Path, rows: list[dict], declined: set[tuple[str, str]]) -> list[str]:
    """One line per (kit piece, source) whose source changed since the recorded commit."""
    lines: list[str] = []
    for row in rows:
        commit = row["commit"]
        if git(starter, "cat-file", "-e", f"{commit}^{{commit}}").returncode != 0:
            sys.exit(f"check-upstream: commit {commit[:12]} (row `{row['kit']}`) is not in {starter}; fetch the checkout or fix UPSTREAM.md")
        for source in row["sources"]:
            if git(starter, "diff", "--quiet", commit, "HEAD", "--", source).returncode == 0:
                continue
            latest = git(starter, "log", "-1", "--format=%H", "HEAD", "--", source).stdout.strip()
            if is_declined(source, latest, declined):
                continue
            log = git(starter, "log", "--format=%h %s", f"{commit}..HEAD", "--", source).stdout.strip().split("\n")
            gone = git(starter, "cat-file", "-e", f"HEAD:{source}").returncode != 0
            lines.append(f"  {row['kit']} <- {source}{' (deleted upstream)' if gone else ''}: "
                         f"{len(log)} commit(s) since {commit[:7]}: {'; '.join(log)}")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--starter", required=True, type=Path, help="path to a baseline-starter checkout")
    parser.add_argument("--manifest", type=Path, default=Path(__file__).resolve().parent.parent / "UPSTREAM.md")
    args = parser.parse_args(argv)

    if git(args.starter, "rev-parse", "--git-dir").returncode != 0:
        sys.exit(f"check-upstream: {args.starter} is not a git checkout of baseline-starter")
    rows, declined = parse_manifest(args.manifest.read_text())
    head = git(args.starter, "rev-parse", "--short", "HEAD").stdout.strip()
    lines = drift(args.starter, rows, declined)
    sources = sum(len(r["sources"]) for r in rows)
    print(f"Upstream drift (report only) against {args.starter} @ {head}: "
          f"{len(lines)} of {sources} source(s) in {len(rows)} manifest row(s) changed")
    for line in lines:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
