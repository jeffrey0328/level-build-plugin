"""Every principle names what enforces it.

When: always. A principle that nothing enforces is either a missing check or a
judgment call; both are visible only when the table says which one it is.
"""

from __future__ import annotations

import re
from pathlib import Path

from lib import Context, Finding, read_text, rel, table_rows

NAME = "enforcement_table"
DESCRIPTION = "Every principle row names what enforces it."
FIXTURE = "enforcement_table"

RULE_TABLE_HEADER = re.compile(
    r"^\|\s*(?:rule|规则)\b[^|]*\|\s*(?:enforced by|enforcement|强制|由谁强制|执行方式)\b[^|]*\|",
    re.I,
)
NO_MECHANISM = re.compile(r"^\s*(?:none|n/?a|prose|text only|judgment call|判断|文字|无|没有)\b", re.I)


def run(root: Path, depth: str, ctx: Context) -> list[Finding]:
    findings: list[Finding] = []
    tables = sorted(root.glob("skills/**/references/enforcement-table.md"))
    if not tables:
        return [
            Finding(
                "must-fix",
                NAME,
                "no enforcement table: the principles skill keeps references/enforcement-table.md",
                rel(root, root / "skills"),
            )
        ]

    for path in tables:
        where = rel(root, path)
        rows = table_rows(read_text(path), RULE_TABLE_HEADER)
        if not rows:
            findings.append(Finding("must-fix", NAME, "the table has no rows", where))
            continue
        for row in rows:
            rule = row[0] if row else ""
            enforcement = row[1] if len(row) > 1 else ""
            why = row[2] if len(row) > 2 else ""
            if not enforcement:
                findings.append(Finding("must-fix", NAME, f"rule has no enforcement cell: {rule}", where))
            elif NO_MECHANISM.match(enforcement):
                if why:
                    findings.append(Finding("info", NAME, f"judgment call, reason recorded: {rule}", where))
                else:
                    findings.append(
                        Finding("must-fix", NAME, f"rule names no mechanism and records no reason: {rule}", where)
                    )
    return findings
