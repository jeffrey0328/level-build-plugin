"""Committed content stays portable: no machine-local values, no agent app names, one language per file.

When: always for machine-local values; the name, pronoun and language passes run at
full depth.
"""

from __future__ import annotations

from pathlib import Path

from lib import (
    FORBIDDEN_NAMES,
    MACHINE_LOCAL,
    USER_PRONOUN,
    Context,
    Finding,
    cjk_ratio,
    read_text,
    rel,
    strip_fences,
    strip_frontmatter,
    strip_inline_code,
    text_files,
)

NAME = "committed_hygiene"
DESCRIPTION = "Committed content carries no machine-local values, no agent app names and one language per file."
FIXTURE = "committed_hygiene"

CHINESE_FILES = {"README.md", "DEVLOG.md"}


def run(root: Path, depth: str, ctx: Context) -> list[Finding]:
    findings: list[Finding] = []
    skills_root = root / "skills"

    for path in text_files(root):
        where = rel(root, path)
        text = read_text(path)

        if path.name != "DEVLOG.md":
            for pattern, label in MACHINE_LOCAL:
                for match in pattern.finditer(text):
                    line = text[: match.start()].count("\n") + 1
                    findings.append(
                        Finding("must-fix", NAME, f"{label} in committed content: {match.group(0)!r}", f"{where}:{line}")
                    )

        if depth != "full" or not path.is_relative_to(skills_root):
            continue

        prose = strip_fences(text)

        for match in FORBIDDEN_NAMES.finditer(prose):
            line = prose[: match.start()].count("\n") + 1
            findings.append(
                Finding("must-fix", NAME, f"agent app name in a bundled skill: {match.group(0)!r}", f"{where}:{line}")
            )

        for match in USER_PRONOUN.finditer(prose):
            line = prose[: match.start()].count("\n") + 1
            findings.append(
                Finding("review", NAME, f"pronoun standing in for the user: {match.group(0)!r}", f"{where}:{line}")
            )

        if path.suffix.lower() != ".md":
            continue
        body = strip_inline_code(strip_frontmatter(prose))
        ratio = cjk_ratio(body)
        if path.name in CHINESE_FILES:
            if ratio < 0.05:
                findings.append(Finding("must-fix", NAME, f"this human page is not Chinese (ratio {ratio:.2f})", where))
            elif ratio < 0.10:
                findings.append(Finding("review", NAME, f"this human page reads as barely Chinese (ratio {ratio:.2f})", where))
        elif ratio > 0.15:
            findings.append(Finding("must-fix", NAME, f"this agent-facing file is not English (ratio {ratio:.2f})", where))
        elif ratio > 0.08:
            findings.append(Finding("review", NAME, f"this agent-facing file carries Chinese prose (ratio {ratio:.2f})", where))

    return findings
