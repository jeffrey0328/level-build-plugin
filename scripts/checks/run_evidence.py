"""A level change is proved by a read-back, and a modified file has a backup copy in the run folder.

When: when the check tool is given the run folder of a level change (`--run`),
which happens before an agent reports that change. Without a run folder the check
reports that it covered nothing.
"""

from __future__ import annotations

import json
from pathlib import Path

from lib import Context, Finding, read_text, rel

NAME = "run_evidence"
DESCRIPTION = "The run folder carries a read-back whose values agree with the change, and a backup of every modified file."
FIXTURE = "run_evidence"


def run(root: Path, depth: str, ctx: Context) -> list[Finding]:
    run_dir = ctx.run_dir
    if run_dir is None:
        return [Finding("info", NAME, "not covered: no run folder given, so no level change was checked", None)]
    if not run_dir.is_dir():
        return [Finding("must-fix", NAME, "the run folder does not exist", str(run_dir))]

    readback = run_dir / "readback.json"
    if not readback.is_file():
        return [
            Finding(
                "must-fix",
                NAME,
                "the run has no readback.json: a change without a read-back is not proved",
                rel(root, run_dir),
            )
        ]

    where = rel(root, readback)
    try:
        data = json.loads(read_text(readback))
    except json.JSONDecodeError as error:
        return [Finding("must-fix", NAME, f"readback.json is not valid JSON: {error}", where)]
    if not isinstance(data, dict):
        return [Finding("must-fix", NAME, "readback.json must hold one object", where)]

    findings: list[Finding] = []
    target = str(data.get("target", "")).strip()
    written_by = str(data.get("written_by", "")).strip()
    read_back_by = str(data.get("read_back_by", "")).strip()
    items = data.get("items")

    if not target:
        findings.append(Finding("must-fix", NAME, "readback.json names no target", where))
    if not written_by:
        findings.append(Finding("must-fix", NAME, "readback.json names no tool that wrote the change", where))
    if not read_back_by:
        findings.append(Finding("must-fix", NAME, "readback.json names no tool that read it back", where))

    if not isinstance(items, list) or not items:
        findings.append(
            Finding("must-fix", NAME, "readback.json lists no item: a read-back with nothing in it proves nothing", where)
        )
        items = []

    for index, item in enumerate(items):
        if not isinstance(item, dict):
            findings.append(Finding("must-fix", NAME, f"item {index} is not an object", where))
            continue
        what = str(item.get("what", "")).strip()
        if not what or "expected" not in item or "actual" not in item:
            findings.append(Finding("must-fix", NAME, f"item {index} needs what, expected and actual", where))
            continue
        if item["expected"] != item["actual"]:
            findings.append(
                Finding(
                    "must-fix",
                    NAME,
                    f"the read-back contradicts the change: {what} — expected {item['expected']!r}, read {item['actual']!r}",
                    where,
                )
            )

    backup = str(data.get("backup", "")).strip()
    if backup and not (run_dir / backup.replace("\\", "/")).is_file():
        findings.append(Finding("must-fix", NAME, f"the recorded backup copy does not exist: {backup}", where))

    if target and ctx.project is not None:
        candidate = Path(target)
        target_path = candidate if candidate.is_absolute() else (ctx.project / target.replace("\\", "/"))
        if target_path.is_file() and not backup:
            findings.append(
                Finding(
                    "must-fix",
                    NAME,
                    f"an existing file was modified and the run records no backup copy: {target}",
                    where,
                )
            )

    return findings
