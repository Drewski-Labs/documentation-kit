#!/usr/bin/env python3
"""Self-test for the kit-only drift report. Python 3 stdlib only.

    python3 scripts/test-check-upstream.py

Kit-only, like scripts/check-upstream.py itself: never copied into a docs repo.
"""

from __future__ import annotations

import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path

_spec = importlib.util.spec_from_file_location("check_upstream", Path(__file__).parent / "check-upstream.py")
cu = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cu)


def git(cwd: Path, *args: str) -> str:
    env = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid",
           "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1", "PATH": "/usr/bin:/bin:/usr/local/bin:/opt/homebrew/bin"}
    return subprocess.run(["git", *args], cwd=cwd, env=env, capture_output=True, text=True, check=True).stdout.strip()


MANIFEST = """# Upstream manifest

## Manifest

| Kit path | Source (`baseline-starter` path) | Source commit | Use | Notes |
| -------- | -------------------------------- | ------------- | --- | ----- |
| `README.md` | `README.md` | `{c1}` | rewritten | |
| `docs/rubrics/x.md` (SEC-06) | `docs/A.md` §2, `docs/B.md` | `{c1}` | rubric | |
| `CLAUDE.md` | `CLAUDE.md` | `{c1}` | rewritten | |

## Declined upstream changes

| Source path | Starter commit | Why declined |
| ----------- | -------------- | ------------ |
{declined}
"""


class Drift(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.starter = Path(self._tmp.name) / "starter"
        (self.starter / "docs").mkdir(parents=True)
        git(self.starter, "init", "-q", "-b", "main")
        for name in ("README.md", "CLAUDE.md", "docs/A.md", "docs/B.md"):
            (self.starter / name).write_text(f"# {name}\n")
        git(self.starter, "add", ".")
        git(self.starter, "commit", "-q", "-m", "c1")
        self.c1 = git(self.starter, "rev-parse", "HEAD")
        (self.starter / "docs" / "B.md").write_text("# changed\n")
        git(self.starter, "commit", "-q", "-am", "change B")
        self.c2 = git(self.starter, "rev-parse", "HEAD")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def report(self, declined: str = "| — | — | — |") -> list[str]:
        rows, declined_set = cu.parse_manifest(MANIFEST.format(c1=self.c1, declined=declined))
        return cu.drift(self.starter, rows, declined_set)

    def test_parse_manifest_reads_every_source_path(self) -> None:
        rows, declined = cu.parse_manifest(MANIFEST.format(c1=self.c1, declined="| — | — | — |"))
        self.assertEqual([(r["kit"], r["sources"]) for r in rows],
                         [("README.md", ["README.md"]), ("docs/rubrics/x.md", ["docs/A.md", "docs/B.md"]), ("CLAUDE.md", ["CLAUDE.md"])])
        self.assertEqual(declined, set())

    def test_changed_source_is_reported_with_its_commit(self) -> None:
        joined = "\n".join(self.report())
        self.assertIn("docs/B.md", joined)
        self.assertIn(self.c2[:7], joined)
        self.assertNotIn("README.md", joined)
        self.assertNotIn("CLAUDE.md", joined)

    def test_declined_change_is_not_reported(self) -> None:
        self.assertEqual(self.report(declined=f"| `docs/B.md` | `{self.c2}` | not relevant to the kit |"), [])

    def test_a_later_change_after_a_declined_one_is_reported(self) -> None:
        (self.starter / "docs" / "B.md").write_text("# changed again\n")
        git(self.starter, "commit", "-q", "-am", "change B again")
        joined = "\n".join(self.report(declined=f"| `docs/B.md` | `{self.c2}` | not relevant |"))
        self.assertIn("docs/B.md", joined)

    def test_unknown_commit_stops_the_run(self) -> None:
        rows, declined = cu.parse_manifest(MANIFEST.format(c1="f" * 40, declined="| — | — | — |"))
        with self.assertRaises(SystemExit):
            cu.drift(self.starter, rows, declined)

    def test_a_folder_that_is_not_a_git_repo_stops_the_run(self) -> None:
        with self.assertRaises(SystemExit):
            cu.main(["--starter", str(Path(self._tmp.name))])


if __name__ == "__main__":
    unittest.main(verbosity=2)
