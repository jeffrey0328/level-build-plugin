"""The project's own scene standards: registered ones point at a check that exists, unregistered ones are reported as not covered.

When: always. Until the user registers standards in the principles skill's
`references/scene-standards.md`, a run proves nothing about the project's own
rules, and the report says so instead of reading as a pass.
"""

from __future__ import annotations

import re
from pathlib import Path

from lib import Context, Finding, read_text, rel, table_rows

NAME = "project_standards"
DESCRIPTION = "Registered project standards name a check that exists; unregistered ones are reported as not covered."
FIXTURE = "project_standards"

SCRIPTS = Path(__file__).resolve().parents[1]
STANDARDS_HEADER = re.compile(
    r"^\|\s*(?:standard|标准)\b[^|]*\|\s*(?:check|checked by|检查)\b[^|]*\|",
    re.I,
)
JUDGMENT = re.compile(r"^\s*(?:judgment|judgement|判断|人工)\b", re.I)


def run(root: Path, depth: str, ctx: Context) -> list[Finding]:
    findings: list[Finding] = []
    files = sorted(root.glob("skills/**/references/scene-standards.md"))
    if not files:
        return [
            Finding(
                "must-fix",
                NAME,
                "no standards slot: the principles skill keeps references/scene-standards.md",
                rel(root, root / "skills"),
            )
        ]

    for path in files:
        where = rel(root, path)
        rows = table_rows(read_text(path), STANDARDS_HEADER)
        registered = [row for row in rows if row and row[0].strip()]

        if not registered:
            findings.append(
                Finding(
                    "info",
                    NAME,
                    "not covered: no project standard is registered, so this run proves nothing about the project's own scene rules",
                    where,
                )
            )
            continue

        for row in registered:
            standard = row[0]
            check = row[1] if len(row) > 1 else ""
            if not check:
                findings.append(
                    Finding("must-fix", NAME, f"standard names no check: {standard} — name a check module or write judgment", where)
                )
                continue
            if JUDGMENT.match(check):
                findings.append(Finding("info", NAME, f"not covered by a script, a person judges it: {standard}", where))
                continue
            # A check is named by its module name; a path relative to the plugin root also works.
            named = check.replace("\\", "/")
            target = root / named
            if not target.suffix:
                target = root / "scripts" / "checks" / f"{named}.py"
            if not target.is_file():
                findings.append(Finding("must-fix", NAME, f"standard names a check that does not exist: {check}", where))
            elif not target.resolve().is_relative_to((SCRIPTS / "checks").resolve()):
                findings.append(Finding("review", NAME, f"standard names a check outside the checks folder: {check}", where))

    return findings
