#!/usr/bin/env python3
"""Self-test for the docs gate. Python 3 stdlib only.

    python3 scripts/test-check-docs.py

A gate nobody has watched FAIL is not a gate: it is an assertion about itself. Each case
below injects one defect and asserts the check fires, plus negative controls for things that
must NOT fire (fenced sample links, `:227` line refs, template placeholders, links to files that
only exist in a docs repo).

Ported from baseline-starter (scripts/test-check-docs.py @ 8b598d5). Cases marked KIT were
added for this kit, and each was run against the starter's unmodified gate first and seen to
fail there.
"""

from __future__ import annotations

import importlib.util
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

_spec = importlib.util.spec_from_file_location("check_docs", Path(__file__).parent / "check-docs.py")
cd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cd)


class Case(unittest.TestCase):
    def setUp(self) -> None:
        cd.failures.clear()
        cd.permitted.clear()
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / "docs").mkdir()
        (self.root / "docs" / "real.md").write_text("# real\n")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def links(self, rel: str, text: str) -> None:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        cd.check_links(p, Path(rel), text, self.root)

    # --- links ----------------------------------------------------------
    def test_broken_doc_link_fails(self) -> None:
        self.links("docs/a.md", "see [x](gone.md)")
        self.assertEqual(len(cd.failures), 1)
        self.assertIn("missing", cd.failures[0])

    def test_existing_doc_link_passes(self) -> None:
        self.links("docs/a.md", "see [x](real.md)")
        self.assertEqual(cd.failures, [])

    def test_link_inside_fenced_block_is_ignored(self) -> None:
        self.links("docs/a.md", "```\n[x](totally-made-up.md)\n```\n")
        self.assertEqual(cd.failures, [])

    def test_line_reference_is_stripped(self) -> None:
        self.links("docs/a.md", "see [x](real.md:227)")
        self.assertEqual(cd.failures, [])

    def test_placeholder_target_is_ignored(self) -> None:
        self.links("docs/a.md", "see [x](probes/PROBE-<NN>-<slug>.md)")
        self.assertEqual(cd.failures, [])

    def test_code_ref_in_current_system_doc_fails(self) -> None:
        self.links("docs/a.md", "see [code](../src/gone.ts)")
        self.assertEqual(len(cd.failures), 1)

    def test_relative_code_ref_in_dated_record_fails(self) -> None:
        # KIT: code is cited with pinned links, which never rot, so the starter's
        # dated-record exception for relative code refs doesn't apply (00 §4.5).
        self.links("docs/status-reports/s.md", "see [code](../../src/gone.ts)")
        self.assertEqual(len(cd.failures), 1)
        self.assertEqual(cd.permitted, [])

    def test_template_link_resolves_from_its_destination(self) -> None:
        (self.root / "templates").mkdir()
        self.links("templates/PROBE-REPORT-TEMPLATE.md", "see [w](../docs/real.md)")
        self.assertEqual(len(cd.failures), 1, "wrong prefix from copy destination must fail")

        cd.failures.clear()
        self.links("templates/PROBE-REPORT-TEMPLATE.md", "see [w](../real.md)")
        self.assertEqual(cd.failures, [], "correct prefix from copy destination must pass")

    def test_component_template_resolves_two_levels_down(self) -> None:
        # KIT: per-component templates land in docs/components/<name>/.
        (self.root / "templates").mkdir()
        self.links("templates/GETTING-STARTED-TEMPLATE.md", "see [w](../../real.md)")
        self.assertEqual(cd.failures, [])
        self.links("templates/GETTING-STARTED-TEMPLATE.md", "see [w](../real.md)")
        self.assertEqual(len(cd.failures), 1)

    def test_link_outside_the_repo_fails_even_if_it_exists(self) -> None:
        # KIT: a link to a sibling folder resolves on one machine and nowhere else (a docs
        # repo, CI, another checkout). It must fail even when the target happens to exist.
        outside = self.root.parent / f"{self.root.name}-sibling"
        outside.mkdir()
        try:
            (outside / "README.md").write_text("# sibling\n")
            self.links("README.md", f"see [s](../{outside.name}/README.md)")
            self.assertEqual(len(cd.failures), 1)
            self.assertIn("outside this repo", cd.failures[0])
        finally:
            (outside / "README.md").unlink()
            outside.rmdir()

    # --- project-only targets (B2) ---------------------------------------
    def test_project_only_file_is_permitted_from_a_template(self) -> None:
        (self.root / "templates").mkdir()
        self.links("templates/DOC-PLAN-TEMPLATE.md", "see [i](02_INVENTORY.md)")
        self.assertEqual(cd.failures, [])
        self.assertEqual(len(cd.permitted), 1)

    def test_typoed_numbered_doc_fails(self) -> None:
        # KIT (B2): the starter permitted any docs/0N_NAME.md, typos included.
        (self.root / "templates").mkdir()
        self.links("templates/DOC-PLAN-TEMPLATE.md", "see [i](02_INVENTRY.md)")
        self.assertEqual(len(cd.failures), 1)

    def test_wrong_depth_into_project_folder_fails(self) -> None:
        # KIT (B2): a status report lives in docs/status-reports/, so a link missing its
        # ../ resolves INSIDE that folder, which the starter's folder pattern waved through.
        (self.root / "templates").mkdir()
        self.links("templates/STATUS-REPORT-TEMPLATE.md", "see [w](00_WAYS_OF_WORKING.md)")
        self.assertEqual(len(cd.failures), 1)
        self.assertEqual(cd.permitted, [])

    def test_project_folder_link_itself_is_permitted(self) -> None:
        (self.root / "templates").mkdir()
        self.links("templates/README-TEMPLATE.md", "see [s](docs/status-reports/)")
        self.assertEqual(cd.failures, [])
        self.assertEqual(len(cd.permitted), 1)

    # --- kit-only files ---------------------------------------------------
    def test_carried_doc_linking_a_kit_only_file_fails(self) -> None:
        # KIT: files carried into docs repos must not link kit-only files, which a
        # docs repo doesn't have.
        (self.root / "UPSTREAM.md").write_text("# u\n")
        self.links("docs/a.md", "see [u](../UPSTREAM.md)")
        self.assertEqual(len(cd.failures), 1)
        self.assertIn("kit-only", cd.failures[0])

    def test_kit_readme_may_link_a_kit_only_file(self) -> None:
        (self.root / "CONVERSION-TRACKER.md").write_text("# t\n")
        self.links("README.md", "see [t](CONVERSION-TRACKER.md)")
        self.assertEqual(cd.failures, [])

    def test_kit_readme_link_to_absent_kit_only_file_is_permitted(self) -> None:
        # In a docs repo the kit README becomes KIT-README.md and the tracker is absent.
        self.links("KIT-README.md", "see [t](CONVERSION-TRACKER.md)")
        self.assertEqual(cd.failures, [])
        self.assertEqual(len(cd.permitted), 1)

    # --- frontmatter ----------------------------------------------------
    def fm(self, rel: str, text: str, ids: dict | None = None) -> None:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        cd.check_frontmatter(p, Path(rel), text, ids if ids is not None else {})

    def test_missing_frontmatter_fails(self) -> None:
        self.fm("docs/a.md", "# no frontmatter\n")
        self.assertEqual(len(cd.failures), 1)

    def test_id_type_mismatch_fails(self) -> None:
        self.fm("docs/a.md", "---\nid: DOC-THING\ntype: probe\nstatus: Open\n---\n")
        self.assertIn("does not match type", cd.failures[0])

    def test_kit_types_need_their_prefixes(self) -> None:
        # KIT: probe, capability, screen-inventory and assessment have their own prefixes.
        for doc_type, good, bad in [
            ("probe", "PROBE-01", "SPIKE-01"),
            ("capability", "CAP-export", "FEAT-export"),
            ("screen-inventory", "UX-admin", "DOC-admin"),
            ("assessment", "ASMT-2026-12-20-x", "REV-2026-12-20-x"),
        ]:
            cd.failures.clear()
            self.fm("docs/a.md", f"---\nid: {good}\ntype: {doc_type}\nstatus: Draft\n---\n")
            self.assertEqual(cd.failures, [], f"{good} should pass as {doc_type}")
            self.fm("docs/a.md", f"---\nid: {bad}\ntype: {doc_type}\nstatus: Draft\n---\n")
            self.assertEqual(len(cd.failures), 1, f"{bad} should fail as {doc_type}")

    def test_duplicate_id_fails(self) -> None:
        self.fm("docs/a.md", "---\nid: DOC-X\ntype: standard\nstatus: Accepted\n---\n",
                ids={"DOC-X": Path("docs/other.md")})
        self.assertIn("duplicate id", cd.failures[0])

    def test_placeholder_id_fails_in_a_real_doc(self) -> None:
        self.fm("docs/a.md", "---\nid: DOC-<slug>\ntype: standard\nstatus: Accepted\n---\n")
        self.assertIn("placeholder", cd.failures[0])

    def test_placeholder_id_passes_in_a_template(self) -> None:
        self.fm("docs/adr/ADR-TEMPLATE.md", "---\nid: ADR-<NNNN>\ntype: adr\nstatus: Inferred\n---\n")
        self.assertEqual(cd.failures, [])

    # --- tables & headings ----------------------------------------------
    def test_ragged_table_fails(self) -> None:
        cd.check_tables(Path("docs/a.md"), "| a | b |\n| - | - |\n| 1 | 2 | 3 |\n")
        self.assertIn("ragged", cd.failures[0])

    def test_table_without_header_separator_fails(self) -> None:
        cd.check_tables(Path("docs/a.md"), "| a | b |\n| 1 | 2 |\n")
        self.assertIn("no header separator", cd.failures[0])

    def test_well_formed_table_passes(self) -> None:
        cd.check_tables(Path("docs/a.md"), "| a | b |\n| - | - |\n| 1 | 2 |\n")
        self.assertEqual(cd.failures, [])

    def test_heading_gap_fails(self) -> None:
        cd.check_headings(Path("docs/a.md"), "## 1. one\n## 2. two\n## 4. four\n")
        self.assertIn("renumbering drift", cd.failures[0])

    def test_contiguous_headings_pass(self) -> None:
        cd.check_headings(Path("docs/a.md"), "## 1. one\n## 2. two\n## 3. three\n")
        self.assertEqual(cd.failures, [])

    # --- README tree ----------------------------------------------------
    def test_readme_tree_detects_both_directions(self) -> None:
        (self.root / "README.md").write_text(
            "# r\n\n```\nrepo/\n├─ listed-but-absent.md\n└─ docs/\n```\n"
        )
        cd.check_readme_tree(self.root)
        joined = "\n".join(cd.failures)
        self.assertIn("listed-but-absent.md", joined)  # listed, does not exist
        self.assertIn("real.md", joined)               # exists, not listed

    def test_readme_tree_ignores_names_in_comments(self) -> None:
        # KIT (B1): `# becomes KIT-README.md` is a comment, not a listed file.
        (self.root / "README.md").write_text(
            "# r\n\n```\nrepo/\n├─ README.md   # becomes KIT-README.md\n└─ docs/\n   └─ real.md\n```\n"
        )
        cd.check_readme_tree(self.root)
        self.assertEqual(cd.failures, [])

    def test_readme_tree_never_looks_inside_repos(self) -> None:
        # KIT: clones of the documented repos live in repos/ and are never part of the kit.
        (self.root / "repos" / "acme" / "api").mkdir(parents=True)
        (self.root / "repos" / "acme" / "api" / "NOTES.md").write_text("# n\n")
        (self.root / "README.md").write_text("# r\n\n```\nrepo/\n├─ README.md\n└─ docs/\n   └─ real.md\n```\n")
        cd.check_readme_tree(self.root)
        self.assertEqual(cd.failures, [])

    def test_readme_tree_check_self_disables_without_a_tree_block(self) -> None:
        (self.root / "README.md").write_text("# r\n\nNo tree here.\n")
        note = cd.check_readme_tree(self.root)
        self.assertEqual(cd.failures, [])
        self.assertIsNotNone(note)


class Labels(unittest.TestCase):
    """KIT (option A): confidence labels are well-formed (00_WAYS_OF_WORKING.md §4.2)."""

    def setUp(self) -> None:
        cd.failures.clear()

    def check(self, text: str) -> list[str]:
        cd.failures.clear()
        cd.check_labels(Path("docs/a.md"), text)
        return list(cd.failures)

    def test_well_formed_labels_pass(self) -> None:
        self.assertEqual(self.check("It retries (inferred). Chosen for audit (confirmed: J. Owner, 2026-12-14)."), [])

    def test_confirmed_without_name_and_date_fails(self) -> None:
        self.assertEqual(len(self.check("Deliberate (confirmed).")), 1)

    def test_confirmed_without_date_fails(self) -> None:
        self.assertEqual(len(self.check("Deliberate (confirmed: J. Owner).")), 1)

    def test_confirmed_with_a_non_iso_date_fails(self) -> None:
        self.assertEqual(len(self.check("Deliberate (confirmed: J. Owner, 14 Dec 2026).")), 1)

    def test_confirmed_with_an_impossible_date_fails(self) -> None:
        self.assertEqual(len(self.check("Deliberate (confirmed: J. Owner, 2026-13-40).")), 1)

    def test_label_variants_fail(self) -> None:
        for variant in ("(Inferred)", "(inferred: from names)", "(verified)", "(observed)", "(Confirmed: J. Owner, 2026-12-14)"):
            self.assertEqual(len(self.check(f"Claim {variant}.")), 1, variant)

    def test_ordinary_parentheses_pass(self) -> None:
        self.assertEqual(self.check("Commands (verified by running them). Purpose (inferred unless confirmed). (inferred / confirmed)"), [])

    def test_inline_code_placeholders_and_fences_are_ignored(self) -> None:
        text = "Write `(confirmed)` like `(confirmed: <name>, <YYYY-MM-DD>)`. Or (confirmed: <name>, <YYYY-MM-DD>).\n```\n(confirmed)\n```\n"
        self.assertEqual(self.check(text), [])


class Sourcing(unittest.TestCase):
    """KIT (option B): descriptive-doc sections with no citation or label (report only)."""

    CAP = "---\nid: CAP-x\ntype: capability\nstatus: Draft\n---\n# Capability\n\n"

    def gaps(self, text: str, rel: str = "docs/capabilities/x.md") -> list[str]:
        return cd.sourcing_gaps(Path(rel), text)

    def test_section_without_evidence_is_reported(self) -> None:
        text = self.CAP + "## 1. What it does\n\nExports invoices (inferred).\n\n## 2. How it works\n\nIt calls the API.\n"
        self.assertEqual(self.gaps(text), ["§2. How it works"])

    def test_code_citation_and_probe_link_count_as_evidence(self) -> None:
        text = self.CAP + ("## 1. Flow\n\nSee [h](https://github.com/acme/api/blob/" + "a" * 40 + "/src/x.ts).\n\n"
                           "## 2. Setup\n\nRan it ([PROBE-01](../probes/01-setup.md)).\n")
        self.assertEqual(self.gaps(text), [])

    def test_open_questions_section_is_exempt(self) -> None:
        text = self.CAP + "## 1. What it does\n\nIt exports (inferred).\n\n## 2. Open questions and contradictions\n\n| Q | S |\n| - | - |\n"
        self.assertEqual(self.gaps(text), [])

    def test_coverage_sections_are_exempt(self) -> None:
        # K3: a coverage map is a measurement from git's file list, not a claim needing a citation.
        inv = ("---\nid: DOC-INVENTORY\ntype: inventory\nstatus: Draft\n---\n# Inventory\n\n"
               "## 4. Coverage map\n\n| Path | Files | Recon |\n| - | - | - |\n| src | 12 | read |\n")
        sysmap = ("---\nid: DOC-SYSTEM-MAP\ntype: system-map\nstatus: Draft\n---\n# System map\n\n"
                  "## 7. Coverage at a glance\n\n| Component | Docs |\n| - | - |\n| api | 3 |\n")
        self.assertEqual(self.gaps(inv, "docs/02_INVENTORY.md"), [])
        self.assertEqual(self.gaps(sysmap, "docs/01_SYSTEM_MAP.md"), [])

    def test_a_claim_section_mentioning_coverage_in_its_body_is_still_reported(self) -> None:
        # Guard: only the section TITLE exempts it, never a word in the body.
        text = self.CAP + "## 1. How it works\n\nTest coverage is high.\n"
        self.assertEqual(self.gaps(text), ["§1. How it works"])

    def test_non_descriptive_doc_types_are_not_reported(self) -> None:
        text = "---\nid: SR-2026-12-14-x\ntype: status-report\nstatus: Snapshot\n---\n# SR\n\n## 1. What landed\n\nStuff.\n"
        self.assertEqual(self.gaps(text, "docs/status-reports/x.md"), [])

    def test_templates_are_not_reported(self) -> None:
        text = self.CAP + "## 1. What it does\n\nGuidance text.\n"
        self.assertEqual(self.gaps(text, "templates/CAPABILITY-TEMPLATE.md"), [])

    def test_a_citation_inside_a_fence_does_not_count(self) -> None:
        text = self.CAP + "## 1. Flow\n\n```\n[h](https://github.com/acme/api/blob/" + "a" * 40 + "/x.ts)\n```\n"
        self.assertEqual(self.gaps(text), ["§1. Flow"])


class OwnerOnly(unittest.TestCase):
    """KIT (K18): a doc marked `access: owner-only` stays off the front page and docs map."""

    REPORT = ("---\nid: ASMT-2026-01-01-sec\ntype: assessment\nstatus: Snapshot\naccess: owner-only\n---\n"
              "# Assessment\n")

    def setUp(self) -> None:
        cd.failures.clear()

    def run_check(self, extra: dict[str, str]) -> list[str]:
        docs = {Path("docs/assessments/sec.md"): self.REPORT}
        docs.update({Path(k): v for k, v in extra.items()})
        cd.check_owner_only(docs)
        return list(cd.failures)

    def test_front_page_link_fails(self) -> None:
        out = self.run_check({"README.md": "# Docs\n\n[security](docs/assessments/sec.md)\n"})
        self.assertEqual(len(out), 1)
        self.assertIn("owner-only", out[0])
        self.assertIn("README.md:3", out[0])

    def test_docs_map_relative_link_fails(self) -> None:
        out = self.run_check({"docs/README.md": "# Map\n\nSee [it](assessments/sec.md#1-summary).\n"})
        self.assertEqual(len(out), 1)
        self.assertIn("docs/README.md:3", out[0])

    def test_status_report_link_is_allowed(self) -> None:
        sr = "---\nid: SR-x\ntype: status-report\nstatus: Snapshot\n---\n[r](../assessments/sec.md)\n"
        self.assertEqual(self.run_check({"docs/status-reports/x.md": sr}), [])

    def test_link_in_a_fence_is_ignored(self) -> None:
        out = self.run_check({"README.md": "# Docs\n\n```\n[security](docs/assessments/sec.md)\n```\n"})
        self.assertEqual(out, [])

    def test_unrestricted_doc_may_be_linked(self) -> None:
        open_report = self.REPORT.replace("access: owner-only\n", "")
        cd.failures.clear()
        cd.check_owner_only({Path("docs/assessments/sec.md"): open_report,
                             Path("README.md"): "[security](docs/assessments/sec.md)\n"})
        self.assertEqual(cd.failures, [])

    def test_unknown_access_value_fails(self) -> None:
        bad = self.REPORT.replace("owner-only", "secret")
        cd.failures.clear()
        cd.check_owner_only({Path("docs/assessments/sec.md"): bad})
        self.assertEqual(len(cd.failures), 1)
        self.assertIn("access", cd.failures[0])


def git(cwd: Path, *args: str) -> str:
    """Run git for a test fixture; any failure is a broken fixture, so let it raise."""
    env = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid",
           "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1", "PATH": "/usr/bin:/bin:/usr/local/bin:/opt/homebrew/bin"}
    out = subprocess.run(["git", *args], cwd=cwd, env=env, capture_output=True, text=True, check=True)
    return out.stdout.strip()


class CodeLinks(unittest.TestCase):
    """KIT: pinned code links (00_WAYS_OF_WORKING.md §4.3, §4.5) and freshness (§4.6).

    Fixture: an "upstream" repo with one commit, cloned into repos/acme/api (so origin/HEAD
    exists, as with a real clone), then upstream moves on by one commit that changes one of
    the two files, and the clone fetches it.
    """

    URL = "https://github.com/acme/api/blob/{ref}/{path}"

    def setUp(self) -> None:
        cd.failures.clear()
        cd.permitted.clear()
        cd.code_citations.clear()
        self._tmp = tempfile.TemporaryDirectory()
        base = Path(self._tmp.name)
        self.root = base / "docs-repo"
        (self.root / "docs").mkdir(parents=True)
        up = base / "upstream"
        up.mkdir()
        git(up, "init", "-q", "-b", "main")
        (up / "src").mkdir()
        (up / "src" / "auth.ts").write_text("".join(f"line {i}\n" for i in range(1, 11)))
        (up / "src" / "util.ts").write_text("export const x = 1;\n")
        git(up, "add", ".")
        git(up, "commit", "-q", "-m", "first")
        self.sha = git(up, "rev-parse", "HEAD")
        self.clone = self.root / "repos" / "acme" / "api"
        self.clone.parent.mkdir(parents=True)
        git(base, "clone", "-q", str(up), str(self.clone))
        (up / "src" / "auth.ts").write_text("changed\n")
        git(up, "commit", "-q", "-am", "second")
        self.new_sha = git(up, "rev-parse", "HEAD")
        git(self.clone, "fetch", "-q")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def links(self, text: str, rel: str = "docs/a.md") -> None:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        cd.check_links(p, Path(rel), text, self.root)

    def link(self, ref: str, path: str, frag: str = "") -> str:
        return f"see [code]({self.URL.format(ref=ref, path=path)}{frag})"

    def test_pinned_link_to_existing_file_passes(self) -> None:
        self.links(self.link(self.sha, "src/auth.ts"))
        self.assertEqual(cd.failures, [])

    def test_line_range_inside_the_file_passes(self) -> None:
        self.links(self.link(self.sha, "src/auth.ts", "#L3-L10"))
        self.assertEqual(cd.failures, [])

    def test_line_range_past_the_end_fails(self) -> None:
        self.links(self.link(self.sha, "src/auth.ts", "#L3-L11"))
        self.assertEqual(len(cd.failures), 1)
        self.assertIn("line", cd.failures[0])

    def test_branch_link_fails(self) -> None:
        self.links(self.link("main", "src/auth.ts"))
        self.assertEqual(len(cd.failures), 1)
        self.assertIn("not pinned", cd.failures[0])

    def test_short_hash_fails(self) -> None:
        self.links(self.link(self.sha[:7], "src/auth.ts"))
        self.assertEqual(len(cd.failures), 1)
        self.assertIn("not pinned", cd.failures[0])

    def test_missing_clone_fails_loudly(self) -> None:
        self.links(f"see [c](https://github.com/acme/other/blob/{self.sha}/x.ts)")
        self.assertEqual(len(cd.failures), 1)
        self.assertIn("repos/acme/other", cd.failures[0])

    def test_repo_path_cannot_escape_the_clones_folder(self) -> None:
        # The docs repo itself is a git repo in real use; a `..` repo path must not reach it.
        # `../.` under repos/ resolves to the docs repo root, which IS a git repo here.
        git(self.root, "init", "-q")
        self.links(f"see [c](https://github.com/.././blob/{self.sha}/x.ts)")
        self.assertEqual(len(cd.failures), 1)
        self.assertIn("escapes", cd.failures[0])

    def test_commit_not_in_clone_fails(self) -> None:
        self.links(self.link("f" * 40, "src/auth.ts"))
        self.assertEqual(len(cd.failures), 1)
        self.assertIn("fetch", cd.failures[0])

    def test_file_missing_at_that_commit_fails(self) -> None:
        self.links(self.link(self.sha, "src/gone.ts"))
        self.assertEqual(len(cd.failures), 1)
        self.assertIn("src/gone.ts", cd.failures[0])

    def test_non_file_links_on_a_code_host_are_not_checked(self) -> None:
        self.links("see [pr](https://github.com/acme/api/pull/12) and [i](https://github.com/acme/api/issues/3)")
        self.assertEqual(cd.failures, [])

    def test_unconfigured_host_is_not_checked(self) -> None:
        self.links("see [x](https://example.org/acme/api/blob/main/x.ts)")
        self.assertEqual(cd.failures, [])

    def test_placeholder_code_link_is_skipped(self) -> None:
        self.links("see [x](https://github.com/<org>/<repo>/blob/<sha>/<path>)")
        self.assertEqual(cd.failures, [])

    def test_relative_link_into_repos_fails(self) -> None:
        self.links("see [x](../repos/acme/api/src/auth.ts)")
        self.assertEqual(len(cd.failures), 1)
        self.assertIn("pinned", cd.failures[0])

    def test_freshness_reports_a_changed_file_without_failing(self) -> None:
        self.links(self.link(self.sha, "src/auth.ts") + "\n" + self.link(self.sha, "src/util.ts"))
        report = cd.freshness_report(self.root)
        self.assertEqual(cd.failures, [])
        joined = "\n".join(report)
        self.assertIn("docs/a.md", joined)
        self.assertIn("src/auth.ts", joined)
        self.assertNotIn("src/util.ts", joined)

    def test_freshness_is_quiet_when_cited_files_are_unchanged(self) -> None:
        self.links(self.link(self.sha, "src/util.ts"))
        self.assertEqual(cd.freshness_report(self.root), [])

    def test_freshness_is_quiet_at_the_current_head(self) -> None:
        self.links(self.link(self.new_sha, "src/auth.ts"))
        self.assertEqual(cd.freshness_report(self.root), [])


_fspec = importlib.util.spec_from_file_location("fetch_repos", Path(__file__).parent / "fetch-repos.py")
fr = importlib.util.module_from_spec(_fspec)
_fspec.loader.exec_module(fr)


class FetchRepos(unittest.TestCase):
    """KIT: scripts/fetch-repos.py clones or fetches every repo the docs cite, into repos/.

    Offline: git's url.<base>.insteadOf rewrites https://github.com/ to a local folder of
    "hosted" repos, so the real clone and fetch path runs without a network.
    """

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        base = Path(self._tmp.name)
        self.hosts = base / "hosts"
        self.up = self.hosts / "acme" / "api"
        self.up.mkdir(parents=True)
        git(self.up, "init", "-q", "-b", "main")
        (self.up / "x.ts").write_text("one\n")
        git(self.up, "add", ".")
        git(self.up, "commit", "-q", "-m", "first")
        self.sha = git(self.up, "rev-parse", "HEAD")
        self.root = base / "docs-repo"
        (self.root / "docs").mkdir(parents=True)
        self._env = {k: os.environ.get(k) for k in ("GIT_CONFIG_COUNT", "GIT_CONFIG_KEY_0", "GIT_CONFIG_VALUE_0")}
        os.environ.update({"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": f"url.{self.hosts.as_uri()}/.insteadOf",
                           "GIT_CONFIG_VALUE_0": "https://github.com/"})

    def tearDown(self) -> None:
        for k, v in self._env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        self._tmp.cleanup()

    def doc(self, text: str) -> None:
        (self.root / "docs" / "a.md").write_text(text)

    def test_cited_repos_finds_each_repo_once(self) -> None:
        self.doc(f"[a](https://github.com/acme/api/blob/{self.sha}/x.ts) [b](https://github.com/acme/api/blob/{self.sha}/y.ts)")
        self.assertEqual(sorted(fr.cited_repos(self.root)), [("https", "github.com", "acme/api")])

    def test_cited_repos_ignores_placeholders_other_hosts_escapes_and_fences(self) -> None:
        self.doc("[p](https://github.com/<org>/<repo>/blob/<sha>/x) [o](https://example.org/a/b/blob/main/x) "
                 f"[e](https://github.com/.././blob/{self.sha}/x)\n```\n[f](https://github.com/acme/fenced/blob/{self.sha}/x)\n```\n")
        self.assertEqual(fr.cited_repos(self.root), set())

    def test_sync_clones_a_missing_repo_with_origin_head(self) -> None:
        clone = self.root / "repos" / "acme" / "api"
        self.assertEqual(fr.sync(self.root, "https", "github.com", "acme/api"), "cloned")
        self.assertEqual(git(clone, "rev-parse", "refs/remotes/origin/HEAD"), self.sha)

    def test_sync_fetches_an_existing_clone(self) -> None:
        fr.sync(self.root, "https", "github.com", "acme/api")
        (self.up / "x.ts").write_text("two\n")
        git(self.up, "commit", "-q", "-am", "second")
        new = git(self.up, "rev-parse", "HEAD")
        self.assertEqual(fr.sync(self.root, "https", "github.com", "acme/api"), "fetched")
        self.assertEqual(git(self.root / "repos" / "acme" / "api", "rev-parse", "refs/remotes/origin/HEAD"), new)

    def test_sync_fails_loudly_when_the_repo_cannot_be_cloned(self) -> None:
        with self.assertRaises(SystemExit) as raised:
            fr.sync(self.root, "https", "github.com", "acme/missing")
        self.assertIn("acme/missing", str(raised.exception.code))


if __name__ == "__main__":
    unittest.main(verbosity=2)
