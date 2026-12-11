#!/usr/bin/env python3
"""Docs gate — frontmatter, links, tables, heading sequence, README tree.

Carried as-is by the baseline documentation kit. Python 3 stdlib only, no dependencies,
no package manifest. Ported from baseline-starter (scripts/check-docs.py @ 8b598d5); see
UPSTREAM.md in the kit for what changed.

    python3 scripts/check-docs.py          # from the repo root

Implements the link policy in docs/00_WAYS_OF_WORKING.md §4.5:

  * doc -> doc  : STRICT EVERYWHERE. Every target must exist, ADRs and other append-only
                  records included: append-only protects the decision, not a wrong path.
  * doc -> code : code is cited with web links pinned to a FULL commit hash (§4.3). Each one
                  on a configured host (CODE_HOSTS) is checked offline against its clone in
                  repos/<org>/<repo>/: the commit is there, the file exists at it, and any
                  #L line range fits. Branch links and short hashes fail; a missing clone or
                  unfetched commit fails loudly with what to do. Relative links to code,
                  including into repos/, FAIL everywhere.
  * labels      : confidence labels must be well-formed (§4.2): `(inferred)` exactly, or
                  `(confirmed: <name>, <YYYY-MM-DD>)` with a real date. Variants such as
                  `(confirmed)`, `(Inferred)`, `(verified)` or `(observed)` FAIL.
  * sourcing    : REPORT ONLY. In descriptive docs, `##` sections with no code citation, probe
                  link or label are listed. A proxy for "uncited claims", so it never fails.
                  Open-question, pointer and coverage-map sections are skipped.
  * access      : a doc may declare `access: owner-only` (e.g. an assessment with security
                  findings awaiting the owner's fact-check). It must not be linked from
                  README.md or docs/README.md; any other `access` value FAILS.
  * freshness   : REPORT ONLY (§4.6). For each doc, the files it cites are diffed between the
                  cited commit and the clone's fetched default branch (origin/HEAD); docs
                  whose cited files changed are listed. Never fails the gate.
  * project-only: a template may link a file that only exists once a docs repo is underway,
                  but only names in an exact list (and the per-system folders as folders, not
                  their contents). Each such link is printed on every run.
  * kit-only    : CONVERSION-TRACKER.md and UPSTREAM.md exist in the kit, never in a docs
                  repo. Only the kit README (README.md, later KIT-README.md) may link them,
                  and those links are printed rather than failed when the file is absent.
  * outside     : a relative link that resolves outside the repo FAILS, even when the target
                  exists on this machine (a sibling checkout exists nowhere else).
  * lexical     : fenced code blocks are skipped (sample text, not references); a trailing
                  `:227` is a line reference and is stripped before resolving.

Two things worth knowing about what this CANNOT do:
  * A link check verifies that a path resolves, never that it resolves to what the author
    meant. Reusing a retired document's filename is its blind spot.
  * A gate's coverage is exactly the set of properties it checks, so this script prints
    what it scanned AND what it skipped. Read the coverage block; don't assume it.

Per-project configuration is the CONFIG section below and nothing else.
"""

from __future__ import annotations

import posixpath
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

# ---------------------------------------------------------------------------
# CONFIG — the only part a project edits.
# ---------------------------------------------------------------------------

#: Trees whose .md files must carry frontmatter (docs/00_WAYS_OF_WORKING.md §4).
FRONTMATTER_TREES = ("docs",)

#: Directories never walked at all.
#: repos/ holds the gitignored clones of the documented repos: never part of the docs.
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", "repos"}

#: Trees that are link-checked but exempt from frontmatter, with the reason. Printed in
#: the coverage block so the exemption stays visible rather than silent.
FRONTMATTER_EXEMPT_TREES = {
    "examples": "illustrative walkthrough, not product docs",
    "templates": "stencils — their frontmatter is a pre-filled placeholder, checked separately",
}

#: Individual files exempt from frontmatter, with the reason.
FRONTMATTER_EXEMPT_FILES = {
    "templates/RECON-GUIDE.md": "read-only playbook, never copied into docs/",
    "templates/OWNER-INTERVIEW-GUIDE.md": "read-only playbook, never copied into docs/",
    "templates/DIAGRAM-GUIDE.md": "read-only playbook, never copied into docs/",
    "templates/README-TEMPLATE.md": "destination is the repo root, where frontmatter renders as junk",
}

#: id prefix required for each frontmatter `type` (§4's prefix table). Anything not listed
#: must use DEFAULT_ID_PREFIX.
TYPE_ID_PREFIX = {
    "adr": "ADR-",
    "probe": "PROBE-",
    "capability": "CAP-",
    "screen-inventory": "UX-",
    "status-report": "SR-",
    "assessment": "ASMT-",
}
DEFAULT_ID_PREFIX = "DOC-"

#: Where each template is COPIED TO. Its links are written for that destination, so they
#: must be resolved from there — the relative prefix is a function of the file being
#: written, never a constant (00_WAYS_OF_WORKING.md §4.5). This mapping is what makes that checkable.
TEMPLATE_DEST = {
    "README-TEMPLATE.md": ".",
    "RECON-GUIDE.md": "templates",  # read in place, never copied
    "OWNER-INTERVIEW-GUIDE.md": "templates",  # read in place, never copied
    "DIAGRAM-GUIDE.md": "templates",  # read in place, never copied
    "GETTING-STARTED-TEMPLATE.md": "docs/components/_",  # docs/components/<name>/
    "DATA-MODEL-TEMPLATE.md": "docs/components/_",
    "INTERFACES-TEMPLATE.md": "docs/components/_",
    "DEPLOY-CONTRACT-TEMPLATE.md": "docs/components/_",
    "CAPABILITY-TEMPLATE.md": "docs/capabilities",
    "SCREEN-INVENTORY-TEMPLATE.md": "docs/ux",
    "PROBE-REPORT-TEMPLATE.md": "docs/probes",
    "STATUS-REPORT-TEMPLATE.md": "docs/status-reports",
    "ASSESSMENT-TEMPLATE.md": "docs/assessments",
}
TEMPLATE_DEST_DEFAULT = "docs"

#: Files that exist in a DOCS REPO built from the kit but not in the kit itself. Only consulted
#: for links inside templates/; permitted-but-printed, never silent. An EXACT list: a pattern
#: such as docs/0N_*.md also permits typos (B2 in the kit's conversion tracker).
PROJECT_ONLY_FILES = {
    "KIT-README.md",
    "docs/01_SYSTEM_MAP.md",
    "docs/02_INVENTORY.md",
    "docs/03_DOC_PLAN.md",
    "docs/03_DOC_PLAN-HISTORY.md",
    "docs/04_PRODUCT_OVERVIEW.md",
    "docs/05_ARCHITECTURE.md",
    "docs/06_DOMAIN_MODEL.md",
    "docs/07_OPERATIONS.md",
}

#: Per-system folders, permitted as FOLDER links only. A link that resolves to a file inside
#: one of them must exist (or use a <placeholder> name): otherwise a template link with the
#: wrong ../ depth lands in the folder and is waved through (B2).
PROJECT_ONLY_DIRS = {
    "docs/components",
    "docs/capabilities",
    "docs/ux",
    "docs/probes",
    "docs/assessments",
    "docs/status-reports",
}

#: Files that exist in the kit and are never copied into a docs repo.
KIT_ONLY_FILES = {"CONVERSION-TRACKER.md", "UPSTREAM.md"}

#: The only files allowed to link KIT_ONLY_FILES: the kit README (README.md in the kit,
#: renamed KIT-README.md in a docs repo). Every other carried file linking one fails.
KIT_ONLY_LINKERS = {"README.md", "KIT-README.md"} | KIT_ONLY_FILES

#: Code hosts whose file links are citations. Each pattern runs on the URL's path and must
#: capture `repo` (the path under repos/, e.g. acme/api), `ref` and `path`. Other links to
#: the same host (PRs, issues, commits) are ordinary links and aren't checked. Add a
#: self-hosted server by adding its host and pattern here.
CODE_HOSTS = {
    "github.com": re.compile(r"^/(?P<repo>[^/]+/[^/]+)/(?:blob|tree)/(?P<ref>[^/]+)/(?P<path>.*)$"),
    "gitlab.com": re.compile(r"^/(?P<repo>.+?)/-/(?:blob|tree)/(?P<ref>[^/]+)/(?P<path>.*)$"),
}

#: Where the clones of the documented repos live: <CLONES_DIR>/<repo>, e.g. repos/acme/api.
CLONES_DIR = "repos"

#: Doc types whose sections are expected to carry evidence (the sourcing report).
DESCRIPTIVE_TYPES = {
    "system-map", "inventory", "product-overview", "architecture", "domain-model",
    "operations", "getting-started", "data-model", "interfaces", "deploy-contract",
    "capability", "screen-inventory",
}

#: Sections the sourcing report skips: they hold questions or pointers, not claims, or (coverage
#: maps) a measurement taken from git's file list rather than a claim needing a citation (K3).
SOURCING_EXEMPT_SECTIONS = re.compile(
    r"open questions|where to go next|outputs and next steps|^\S*\s*coverage", re.IGNORECASE
)

#: Check the README's file-tree block against the real tree. Self-disabling: skipped when
#: the README has no tree block.
CHECK_README_TREE = True

# ---------------------------------------------------------------------------
# Findings
# ---------------------------------------------------------------------------

FENCE = re.compile(r"^\s{0,3}(```|~~~)")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
LINE_REF = re.compile(r":\d+$")
PLACEHOLDER = re.compile(r"[<>]")
NUMBERED_HEADING = re.compile(r"^##\s+(\d+)\.\s")

failures: list[str] = []
permitted: list[str] = []

#: (doc, clone dir, commit, path) for every code citation that checked out, for the freshness report.
code_citations: list[tuple[Path, Path, str, str]] = []


def fail(path: Path, line: int, kind: str, msg: str) -> None:
    failures.append(f"  {path}:{line}  [{kind}] {msg}")


def permit(path: Path, line: int, kind: str, msg: str) -> None:
    permitted.append(f"  {path}:{line}  [{kind}] {msg}")


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def under(path: Path, trees) -> bool:
    s = path.as_posix()
    return any(s == t or s.startswith(t + "/") for t in trees)


def code_lines(text: str):
    """Yield (lineno, line) for lines outside fenced code blocks (§4 lexical rule)."""
    in_fence = False
    marker = ""
    for i, line in enumerate(text.split("\n"), 1):
        m = FENCE.match(line)
        if m:
            if not in_fence:
                in_fence, marker = True, m.group(1)
            elif line.strip().startswith(marker):
                in_fence = False
            continue
        if not in_fence:
            yield i, line


def parse_frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    body = text[3:end]
    out = {}
    for line in body.split("\n"):
        m = re.match(r"^([A-Za-z][\w-]*):\s*(.*?)\s*(?:#.*)?$", line)
        if m and m.group(2):
            out[m.group(1)] = m.group(2).strip()
    return out


def is_template(rel: Path) -> bool:
    """A stencil, not a doc. Lives in templates/ OR is named *-TEMPLATE.md anywhere —
    docs/adr/ADR-TEMPLATE.md sits beside the ADRs it produces."""
    return rel.parts[0] == "templates" or rel.name.endswith("-TEMPLATE.md")


def resolve_base(path: Path, root: Path) -> Path:
    """The directory a file's links are written relative to.

    For a template that is its COPY DESTINATION, not its own location.
    """
    if path.parent.name == "templates" and path.parent.parent == root:
        return root / TEMPLATE_DEST.get(path.name, TEMPLATE_DEST_DEFAULT)
    return path.parent


FULL_HASH = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")
LINE_FRAGMENT = re.compile(r"^L(\d+)(?:-L?(\d+))?$")


def git(clone: Path, *args: str) -> subprocess.CompletedProcess:
    """Run git read-only against a clone. git missing is not a check result: it stops the run."""
    try:
        return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True)
    except FileNotFoundError:
        sys.exit("docs check: git is not installed, and this repo cites code. Install git and re-run.")


def check_code_link(rel: Path, lineno: int, raw: str, root: Path) -> None:
    """A web link on a configured code host, in file-view form, must be pinned and resolve."""
    parts = code_link_parts(raw)
    if parts is None:
        return  # another host, a placeholder, or a PR/issue page: an ordinary link

    repo, ref, path = parts["repo"], parts["ref"], parts["path"]
    if not FULL_HASH.fullmatch(ref):
        fail(rel, lineno, "code-link", f"`{raw}` is not pinned: `{ref}` is a branch or short hash; use the full commit hash")
        return

    if parts["escapes"]:
        fail(rel, lineno, "code-link", f"`{raw}`: repo path `{repo}` escapes {CLONES_DIR}/")
        return

    clone = root / CLONES_DIR / repo
    if not (clone / ".git").exists():
        fail(rel, lineno, "code-link", f"no clone at {CLONES_DIR}/{repo}: run `python3 scripts/fetch-repos.py` (or clone {parts['scheme']}://{parts['host']}/{repo} there), then re-run")
        return
    if git(clone, "cat-file", "-e", f"{ref}^{{commit}}").returncode != 0:
        fail(rel, lineno, "code-link", f"commit {ref[:12]} is not in {CLONES_DIR}/{repo}: fetch the clone, or the hash is wrong")
        return
    kind = git(clone, "cat-file", "-t", f"{ref}:{path}")
    if kind.returncode != 0:
        fail(rel, lineno, "code-link", f"`{path}` does not exist in {repo} at {ref[:12]}")
        return

    lines = LINE_FRAGMENT.match(parts["fragment"])
    if lines and kind.stdout.strip() == "blob":
        last = int(lines.group(2) or lines.group(1))
        size = git(clone, "show", f"{ref}:{path}").stdout.count("\n")
        if last > size:
            fail(rel, lineno, "code-link", f"`{path}` has {size} lines at {ref[:12]}; the link cites line {last}")
            return

    code_citations.append((rel, clone, ref, path))


def default_head(clone: Path) -> str | None:
    """The clone's fetched default branch (origin/HEAD), or None if it isn't set."""
    out = git(clone, "rev-parse", "--verify", "--quiet", "refs/remotes/origin/HEAD")
    return out.stdout.strip() if out.returncode == 0 else None


def freshness_report(root: Path) -> list[str]:
    """Docs whose cited files changed between the cited commit and the default branch head.

    Report only (00_WAYS_OF_WORKING.md §4.6): a stale doc is accurate for the commit it cites.
    """
    heads: dict[Path, str | None] = {}
    stale: dict[Path, set[str]] = {}
    notes: list[str] = []
    for rel, clone, ref, path in code_citations:
        if clone not in heads:
            heads[clone] = default_head(clone)
            if heads[clone] is None:
                notes.append(f"  {clone.relative_to(root)}: no origin/HEAD, so freshness can't be checked (run `git -C {clone.relative_to(root)} remote set-head origin --auto`)")
        head = heads[clone]
        if head is None or head == ref:
            continue
        if git(clone, "diff", "--quiet", ref, head, "--", path).returncode != 0:
            stale.setdefault(rel, set()).add(f"{clone.relative_to(root / CLONES_DIR)}:{path}")
    lines = [f"  {rel}: cited code changed since the cited commit: {', '.join(sorted(files))}" for rel, files in sorted(stale.items())]
    return lines + notes


INLINE_CODE = re.compile(r"`[^`]*`")
#: Parentheses holding just a label word, or the word followed by `:` `,` or a dash.
LABEL_CANDIDATE = re.compile(r"\((?P<word>[A-Za-z]+)(?:\s*[:,\u2014\u2013-][^)]*)?\)")
LABEL_WORDS = {"inferred", "confirmed", "verified", "observed"}
CONFIRMED_LABEL = re.compile(r"\(confirmed: (?P<name>[^,()]+?), (?P<date>\d{4}-\d{2}-\d{2})\)")
H2 = re.compile(r"^##\s+(.*\S)\s*$")


def valid_label(label: str) -> bool:
    if label == "(inferred)":
        return True
    m = CONFIRMED_LABEL.fullmatch(label)
    if not m:
        return False
    try:
        date.fromisoformat(m.group("date"))
    except ValueError:
        return False
    return True


def labels_in(line: str):
    """Yield each label-like `(…)` in a line, skipping inline code and <placeholders>."""
    for m in LABEL_CANDIDATE.finditer(INLINE_CODE.sub("", line)):
        if m.group("word").lower() in LABEL_WORDS and not PLACEHOLDER.search(m.group(0)):
            yield m.group(0)


def code_link_parts(raw: str) -> dict | None:
    """Split a file link on a configured code host into its parts, or None if it isn't one.

    None for: other hosts, <placeholder> links, and non-file pages (PRs, issues) on the host.
    Shared by the gate, the sourcing report and scripts/fetch-repos.py, so all three agree on
    what a code citation is.
    """
    url = urlsplit(raw)
    pattern = CODE_HOSTS.get(url.hostname or "")
    if pattern is None or PLACEHOLDER.search(raw):
        return None
    m = pattern.match(url.path)
    if not m:
        return None
    repo = m.group("repo")
    return {
        "scheme": url.scheme, "host": url.hostname, "repo": repo, "ref": m.group("ref"),
        "path": unquote(m.group("path")).rstrip("/"), "fragment": url.fragment,
        "escapes": any(part in ("", ".", "..") for part in repo.split("/")),
    }


def is_code_citation(raw: str) -> bool:
    parts = code_link_parts(raw)
    return bool(parts and not parts["escapes"] and FULL_HASH.fullmatch(parts["ref"]))


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def check_frontmatter(path: Path, rel: Path, text: str, ids: dict[str, Path]) -> None:
    fm = parse_frontmatter(text)
    template = is_template(rel)

    if fm is None:
        fail(rel, 1, "frontmatter", "missing frontmatter block (id / type / status)")
        return

    for key in ("id", "type", "status"):
        if key not in fm:
            fail(rel, 1, "frontmatter", f"missing required key `{key}`")
    if "id" not in fm or "type" not in fm:
        return

    doc_id, doc_type = fm["id"], fm["type"]
    want = TYPE_ID_PREFIX.get(doc_type, DEFAULT_ID_PREFIX)
    if not doc_id.startswith(want):
        fail(rel, 1, "frontmatter", f"id `{doc_id}` does not match type `{doc_type}` (needs prefix `{want}`)")

    if PLACEHOLDER.search(doc_id):
        # A template's id is a stencil (`SPIKE-<NN>`); prefix is checked, shape is not,
        # and it never joins the uniqueness pool.
        if not template:
            fail(rel, 1, "frontmatter", f"id `{doc_id}` still contains a placeholder")
        return

    if not re.fullmatch(r"[A-Z]+-[A-Za-z0-9][A-Za-z0-9-]*", doc_id):
        fail(rel, 1, "frontmatter", f"id `{doc_id}` is not well-formed (PREFIX-slug)")

    if not template:
        if doc_id in ids:
            fail(rel, 1, "frontmatter", f"duplicate id `{doc_id}` (also in {ids[doc_id]})")
        else:
            ids[doc_id] = rel


def check_links(path: Path, rel: Path, text: str, root: Path) -> None:
    base = resolve_base(path, root)
    template = is_template(rel)
    abs_root = root.resolve()

    for lineno, line in code_lines(text):
        for m in LINK.finditer(line):
            raw = m.group(1)
            if raw.startswith(("http://", "https://")):
                check_code_link(rel, lineno, raw, root)
                continue
            if raw.startswith(("mailto:", "#")):
                continue
            target = raw.split("#")[0]
            if not target:
                continue
            if PLACEHOLDER.search(target):
                continue  # `<slug>` etc. — a stencil path, not a reference
            target = LINE_REF.sub("", target)

            resolved = (base / target).resolve()
            try:
                repo_target = resolved.relative_to(abs_root).as_posix()
            except ValueError:
                repo_target = None

            if repo_target is None:
                # Outside the repo: resolves on one machine at most (a sibling checkout),
                # never in a docs repo or CI. Fail even if it happens to exist here.
                fail(rel, lineno, "link", f"`{raw}` points outside this repo; name it instead of linking it")
                continue

            if repo_target == CLONES_DIR or repo_target.startswith(CLONES_DIR + "/"):
                fail(rel, lineno, "link", f"`{raw}` points into the clones; cite code with a pinned link instead")
                continue

            if repo_target in KIT_ONLY_FILES:
                if rel.as_posix() not in KIT_ONLY_LINKERS:
                    fail(rel, lineno, "link", f"`{raw}` links a kit-only file, which docs repos don't have")
                elif not resolved.exists():
                    permit(rel, lineno, "link", f"`{raw}` -> {repo_target} (kit-only file, absent here)")
                continue

            if resolved.exists():
                continue

            # The PROJECT_ONLY allowance is matched against the RESOLVED repo-relative path
            # (repo_target, above), not the raw target: `../docs/x.md` from docs/probes/
            # resolves to `docs/docs/x.md`, which must fail rather than match its way in.
            shown = f"`{raw}` -> {repo_target or resolved}"

            if template and repo_target and (repo_target in PROJECT_ONLY_FILES or repo_target in PROJECT_ONLY_DIRS):
                permit(rel, lineno, "link", f"{shown} (exists in a docs repo, not in the kit)")
            else:
                fail(rel, lineno, "link", f"{shown} (missing)")


def check_labels(rel: Path, text: str) -> None:
    """Confidence labels are well-formed (00_WAYS_OF_WORKING.md §4.2)."""
    for lineno, line in code_lines(text):
        for label in labels_in(line):
            if valid_label(label):
                continue
            if label.lower() == "(observed)":
                fail(rel, lineno, "label", "`(observed)` isn't a label: an observed claim is shown by its citation")
            else:
                fail(rel, lineno, "label", f"malformed label `{label}`: use `(inferred)` or `(confirmed: <name>, <YYYY-MM-DD>)`")


def sourcing_gaps(rel: Path, text: str) -> list[str]:
    """`##` sections of a descriptive doc with no code citation, probe link or label. Report only."""
    if is_template(rel):
        return []
    fm = parse_frontmatter(text)
    if not fm or fm.get("type") not in DESCRIPTIVE_TYPES:
        return []

    gaps: list[str] = []
    title: str | None = None
    evidence = False

    def close() -> None:
        if title is not None and not evidence and not SOURCING_EXEMPT_SECTIONS.search(title):
            gaps.append(f"§{title}")

    for _, line in code_lines(text):
        m = H2.match(line)
        if m:
            close()
            title, evidence = m.group(1), False
            continue
        if title is None or evidence:
            continue
        if any(valid_label(label) for label in labels_in(line)):
            evidence = True
        for link in LINK.finditer(line):
            raw = link.group(1)
            if is_code_citation(raw) or "probes/" in raw:
                evidence = True
    close()
    return gaps


def check_tables(rel: Path, text: str) -> None:
    block: list[tuple[int, str]] = []

    def flush() -> None:
        if len(block) < 2:
            return
        widths = {row.count("|") for _, row in block}
        if len(widths) > 1:
            fail(rel, block[0][0], "table", f"ragged rows — differing cell counts {sorted(widths)}")
        if not re.fullmatch(r"\|[\s:|-]+\|", block[1][1]):
            fail(rel, block[0][0], "table", "no header separator row — renders as garbage")

    for lineno, line in code_lines(text):
        s = line.strip()
        if s.startswith("|") and s.endswith("|") and len(s) > 1:
            block.append((lineno, s))
        else:
            flush()
            block = []
    flush()


def check_headings(rel: Path, text: str) -> None:
    seen: list[tuple[int, int]] = []
    for lineno, line in code_lines(text):
        m = NUMBERED_HEADING.match(line)
        if m:
            seen.append((lineno, int(m.group(1))))
    for idx, (lineno, num) in enumerate(seen, 1):
        if num != idx:
            fail(rel, lineno, "headings", f"section numbered {num} but is #{idx} in order — renumbering drift")
            return


#: The only value the optional `access` frontmatter key may take (K18).
ACCESS_VALUES = {"owner-only"}
#: The files readers start from; an owner-only doc must not be linked from them (K18).
ENTRY_FILES = (Path("README.md"), Path("docs/README.md"))


def check_owner_only(docs: dict[Path, str]) -> None:
    """A doc marked `access: owner-only` (e.g. an assessment with security findings, before the
    owner has fact-checked it) stays off the front page and the docs map. Other docs (the plan,
    status reports) may link it. `docs` maps repo-relative paths to their text."""
    restricted: set[str] = set()
    for rel, text in docs.items():
        fm = parse_frontmatter(text) or {}
        if "access" not in fm:
            continue
        if fm["access"] not in ACCESS_VALUES:
            fail(rel, 1, "access", f"unknown access `{fm['access']}`: the only value is `owner-only`")
            continue
        restricted.add(rel.as_posix())
    if not restricted:
        return
    for entry in ENTRY_FILES:
        text = docs.get(entry)
        if text is None:
            continue
        for lineno, line in code_lines(text):
            for m in LINK.finditer(line):
                target = m.group(1).split("#")[0]
                if not target or target.startswith(("http://", "https://", "mailto:")):
                    continue
                resolved = posixpath.normpath((entry.parent / target).as_posix())
                if resolved in restricted:
                    fail(entry, lineno, "access",
                         f"links `{target}`, an owner-only doc: keep it off the front page and docs map "
                         "until the owner clears it (remove `access: owner-only` then)")


def check_readme_tree(root: Path) -> str | None:
    readme = root / "README.md"
    if not readme.exists():
        return "no README.md"
    text = readme.read_text()
    blocks = re.findall(r"```[^\n]*\n(.*?)```", text, re.S)
    tree = next((b for b in blocks if "├─" in b or "└─" in b), None)
    if tree is None:
        return "README has no file-tree block"

    # Only the entry itself counts, not its comment: `# becomes KIT-README.md` lists nothing (B1).
    entries = "\n".join(re.split(r"\s#", line, maxsplit=1)[0] for line in tree.split("\n"))
    listed = set(re.findall(r"([A-Za-z0-9_.\-]+\.(?:md|yml|yaml))", entries))
    actual = {
        p.name
        for p in root.rglob("*")
        if p.is_file()
        and p.suffix in (".md", ".yml", ".yaml")
        and not set(p.relative_to(root).parts) & SKIP_DIRS
        and not under(p.relative_to(root), ("examples",))
    }
    for name in sorted(actual - listed):
        fail(Path("README.md"), 1, "readme-tree", f"`{name}` exists but is not in the layout block")
    for name in sorted(listed - actual):
        fail(Path("README.md"), 1, "readme-tree", f"`{name}` is in the layout block but does not exist")
    return None


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    files = sorted(
        p
        for p in root.rglob("*.md")
        if not set(p.relative_to(root).parts) & SKIP_DIRS
    )

    ids: dict[str, Path] = {}
    fm_checked = fm_skipped = 0
    sourcing: dict[Path, list[str]] = {}
    texts: dict[Path, str] = {}

    for path in files:
        rel = path.relative_to(root)
        text = path.read_text()
        texts[rel] = text

        check_links(path, rel, text, root)
        check_labels(rel, text)
        gaps = sourcing_gaps(rel, text)
        if gaps:
            sourcing[rel] = gaps
        check_tables(rel, text)
        check_headings(rel, text)

        exempt = rel.as_posix() in FRONTMATTER_EXEMPT_FILES or under(rel, FRONTMATTER_EXEMPT_TREES)
        if under(rel, FRONTMATTER_TREES) and not exempt:
            check_frontmatter(path, rel, text, ids)
            fm_checked += 1
        else:
            fm_skipped += 1

    check_owner_only(texts)
    readme_note = check_readme_tree(root) if CHECK_README_TREE else "disabled"
    stale = freshness_report(root)

    # --- report -----------------------------------------------------------
    print("docs check\n")
    print("Coverage (a gate's coverage is exactly what it checks; 00_WAYS_OF_WORKING.md §4.7):")
    print(f"  markdown files scanned         : {len(files)}")
    print(f"  links / tables / headings      : all {len(files)}")
    print(f"  frontmatter validated          : {fm_checked}  (unique ids: {len(ids)})")
    print(f"  frontmatter intentionally skipped: {fm_skipped}")
    for tree, why in FRONTMATTER_EXEMPT_TREES.items():
        print(f"      {tree}/ — {why}")
    for name, why in FRONTMATTER_EXEMPT_FILES.items():
        print(f"      {name} — {why}")
    print(f"  README tree check              : {readme_note or 'run'}")
    cited_docs = len({c[0] for c in code_citations})
    print(f"  code citations verified        : {len(code_citations)}  (in {cited_docs} docs; hosts: {', '.join(sorted(CODE_HOSTS))})")

    gap_count = sum(len(g) for g in sourcing.values())
    print(f"\nSourcing (report only, never fails; 00_WAYS_OF_WORKING.md §4.2): {'every section of every descriptive doc has evidence' if not gap_count else f'{gap_count} section(s) with no citation, probe link or label'}")
    for rel, gaps in sorted(sourcing.items()):
        print(f"  {rel}: {', '.join(gaps)}")

    print(f"\nFreshness (report only, never fails; 00_WAYS_OF_WORKING.md §4.6): {'nothing stale' if not stale else f'{len(stale)} line(s)'}")
    for item in stale:
        print(item)

    if permitted:
        print(f"\nPermitted, listed exceptions ({len(permitted)}) — bounded, not a hole:")
        for item in permitted:
            print(item)

    if failures:
        print(f"\nFAILURES ({len(failures)}):")
        for item in failures:
            print(item)
        print("\ndocs check: FAIL")
        return 1

    print("\ndocs check: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
