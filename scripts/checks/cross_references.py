"""Every pointer in a bundled skill resolves, and every tracked file is listed in that skill's 关联记录.

When: always. A pointer to a file that does not exist sends an agent nowhere, and a
关联记录 that misses a file hides who reads it.
"""

from __future__ import annotations

from pathlib import Path

from lib import BACKTICK_PATH, GLOB_CHARS, LINK, Context, Finding, read_text, rel, skill_dirs, strip_fences

NAME = "cross_references"
DESCRIPTION = "Pointers resolve and each skill's 关联记录 lists every file it tracks."
FIXTURE = "cross_references"

TRACKED_DIRS = ["references", "examples", "memory"]


def run(root: Path, depth: str, ctx: Context) -> list[Finding]:
    findings: list[Finding] = []

    for skill in skill_dirs(root):
        where = rel(root, skill)

        for markdown in sorted(skill.rglob("*.md")):
            text = strip_fences(read_text(markdown))
            file_where = rel(root, markdown)

            for target in LINK.findall(text):
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                clean = target.split("#")[0]
                if not clean:
                    continue
                if not (markdown.parent / clean).exists():
                    findings.append(Finding("must-fix", NAME, f"link target does not exist: {target}", file_where))

            for candidate in BACKTICK_PATH.findall(text):
                if GLOB_CHARS & set(candidate):
                    continue
                if (skill / candidate).exists() or (root / candidate).exists():
                    continue
                findings.append(Finding("must-fix", NAME, f"path does not exist: {candidate}", file_where))

        record = skill / "references" / "cross-reference.md"
        if not record.is_file():
            continue
        body = read_text(record)
        for directory in TRACKED_DIRS:
            base = skill / directory
            if not base.is_dir():
                continue
            for path in sorted(base.rglob("*")):
                if not path.is_file() or path.name == "cross-reference.md":
                    continue
                name = path.relative_to(skill).as_posix()
                if name not in body:
                    findings.append(
                        Finding("must-fix", NAME, f"the cross-reference map does not list {name}", rel(root, record))
                    )

    return findings
