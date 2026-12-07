"""Every bundled skill carries its required files, a thin hub and a linked README pair.

When: always. A bundled skill that lost a companion file, or whose hub grew into a
playbook, is a must-fix before the plugin is used or committed.
"""

from __future__ import annotations

import re
from pathlib import Path

from lib import Context, Finding, H2, frontmatter_field, read_text, rel, skill_dirs, strip_frontmatter

NAME = "skill_shape"
DESCRIPTION = "Bundled skills carry their required files, a thin hub and a linked README pair."
FIXTURE = "skill_shape"

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "README-EN.md",
    "DEVLOG.md",
    "kind.txt",
    "references/cross-reference.md",
]
CHINESE_SECTIONS = ["安装", "功能介绍", "怎么用", "常见改动"]
ENGLISH_SECTIONS = ["Install", "Features", "How to use", "Common changes"]
LOAD_MOMENT = re.compile(r"\b(before|when|whenever|while|after)\b", re.I)


def _sections_in_order(text: str, wanted: list[str]) -> list[str]:
    titles = H2.findall(text)
    missing = [title for title in wanted if title not in titles]
    if missing:
        return [f"missing section: {title}" for title in missing]
    positions = [titles.index(title) for title in wanted]
    if positions != sorted(positions):
        return ["sections are out of order"]
    return []


def run(root: Path, depth: str, ctx: Context) -> list[Finding]:
    findings: list[Finding] = []
    skills = skill_dirs(root)
    if not skills:
        return [Finding("must-fix", NAME, "no bundled skill found under skills/", rel(root, root / "skills"))]

    for skill in skills:
        where = rel(root, skill)

        for name in REQUIRED_FILES:
            if not (skill / name).is_file():
                findings.append(Finding("must-fix", NAME, f"required file is missing: {name}", where))

        examples = skill / "examples"
        if not examples.is_dir() or not any(path.is_file() for path in examples.iterdir()):
            findings.append(Finding("must-fix", NAME, "examples/ holds no case and no case index", where))

        kind = read_text(skill / "kind.txt").strip()
        if kind not in {"演进", "底本"}:
            findings.append(Finding("must-fix", NAME, f"kind.txt must be one line 演进 or 底本, found {kind!r}", where))
        elif kind == "演进" and not (skill / "memory" / "pitfalls.md").is_file():
            findings.append(Finding("must-fix", NAME, "an evolving skill keeps memory/pitfalls.md", where))

        hub = read_text(skill / "SKILL.md")
        name = frontmatter_field(hub, "name")
        description = frontmatter_field(hub, "description")
        if not name:
            findings.append(Finding("must-fix", NAME, "SKILL.md frontmatter has no name", where))
        if not description:
            findings.append(Finding("must-fix", NAME, "SKILL.md frontmatter has no description", where))
        elif not LOAD_MOMENT.search(description[:300]):
            findings.append(
                Finding("must-fix", NAME, "the first 300 characters of the description state no moment to load", where)
            )

        body = strip_frontmatter(hub)
        lines = len(body.splitlines())
        chars = len(body)
        if lines > 160 or chars > 8000:
            findings.append(Finding("must-fix", NAME, f"hub is a playbook: {lines} lines, {chars} characters", where))
        elif lines > 100 or chars > 4000:
            findings.append(Finding("review", NAME, f"hub is long: {lines} lines, {chars} characters", where))

        readme = read_text(skill / "README.md")
        readme_en = read_text(skill / "README-EN.md")
        if "[English](README-EN.md)" not in readme:
            findings.append(Finding("must-fix", NAME, "README.md does not link to README-EN.md", where))
        if "[中文](README.md)" not in readme_en:
            findings.append(Finding("must-fix", NAME, "README-EN.md does not link to README.md", where))
        for problem in _sections_in_order(readme, CHINESE_SECTIONS):
            findings.append(Finding("must-fix", NAME, f"README.md {problem}", where))
        for problem in _sections_in_order(readme_en, ENGLISH_SECTIONS):
            findings.append(Finding("must-fix", NAME, f"README-EN.md {problem}", where))

    return findings
