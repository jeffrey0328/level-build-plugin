"""One entry point for every check this plugin ships.

When: the plugin's check tool or the `/level-build-check` command runs it; an agent
runs it before reporting a level change; a maintainer runs it before committing to
this repository.

Usage:
  python scripts/run_checks.py --project PATH [--run PATH] [--depth quick|full] [--selftest] [--only NAME ...] [--json]

  --project   game project root; the report is written under <project>/Saved/LevelBuild/<run>/
  --run       the run folder of the level change being checked (the folder that holds readback.json)
  --depth     quick = structure, pointers and machine-local values; full = everything (default)
  --selftest  run every check against its own broken sample and require it to fail
  --only      run the named checks only
  --json      print the report as JSON instead of text

Exit code: 1 when a must-fix finding exists, or when a self-test does not fail as
it must; otherwise 0. A run never claims more than it proved: skipped checks and
unregistered project standards are listed as not covered.
"""

from __future__ import annotations

import argparse
import importlib
import json
import sys
import time
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
PLUGIN_ROOT = SCRIPTS.parent
sys.path.insert(0, str(SCRIPTS))

from lib import Context, Finding, rel  # noqa: E402


def discover() -> list:
    modules = []
    for path in sorted((SCRIPTS / "checks").glob("*.py")):
        if path.name.startswith("_"):
            continue
        modules.append(importlib.import_module(f"checks.{path.stem}"))
    return modules


def selftest(module) -> tuple[bool, str]:
    fixture_name = getattr(module, "FIXTURE", None)
    if not fixture_name:
        return False, "no broken sample registered"
    fixture = SCRIPTS / "fixtures" / fixture_name
    if not fixture.is_dir():
        return False, f"broken sample missing: {rel(PLUGIN_ROOT, fixture)}"
    sample_run = fixture / "run"
    ctx = Context(project=None, run_dir=sample_run if sample_run.is_dir() else None)
    findings = module.run(fixture, "full", ctx)
    if any(finding.level == "must-fix" for finding in findings):
        return True, "fails on its broken sample"
    return False, "did NOT fail on its broken sample"


def render(meta: dict, findings: list[Finding], selftests: list[tuple[str, bool, str]]) -> str:
    must_fix = [f for f in findings if f.level == "must-fix"]
    review = [f for f in findings if f.level == "review"]
    notes = [f for f in findings if f.level == "info"]

    lines = [
        "Level build check",
        "",
        f"Plugin root: {meta['plugin_root']}",
        f"Project: {meta['project'] or 'not given'}",
        f"Depth: {meta['depth']}",
        f"Checks run: {', '.join(meta['checks']) or 'none'}",
        "",
        f"Result: {'FAIL' if must_fix else 'PASS'} — {len(must_fix)} must-fix, {len(review)} review, {len(notes)} notes",
        "",
    ]

    def section(title: str, items: list[Finding]) -> None:
        if not items:
            return
        lines.append(f"## {title}")
        for finding in items:
            where = f" ({finding.path})" if finding.path else ""
            lines.append(f"- [{finding.check}] {finding.message}{where}")
        lines.append("")

    section("Must-fix", must_fix)
    section("Review", review)
    section("Not covered and notes", notes)

    if selftests:
        lines.append("## Self-test")
        for name, ok, detail in selftests:
            lines.append(f"- {name}: {'ok' if ok else 'FAILED'} — {detail}")
        lines.append("")

    if meta.get("report"):
        lines.append(f"Report: {meta['report']}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the level build checks.")
    parser.add_argument("--project", type=Path, help="Game project root.")
    parser.add_argument("--run", type=Path, help="Run folder of the level change being checked.")
    parser.add_argument("--depth", choices=["quick", "full"], default="full")
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--only", nargs="*", default=None, help="Run only these checks.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    modules = discover()
    if args.only:
        wanted = set(args.only)
        modules = [module for module in modules if module.NAME in wanted]

    project = args.project.resolve() if args.project else None
    run_dir = args.run.resolve() if args.run else None
    ctx = Context(project=project, run_dir=run_dir)

    findings: list[Finding] = []
    for module in modules:
        findings.extend(module.run(PLUGIN_ROOT, args.depth, ctx))

    selftests: list[tuple[str, bool, str]] = []
    if args.selftest:
        for module in discover():
            ok, detail = selftest(module)
            selftests.append((module.NAME, ok, detail))

    meta = {
        "plugin_root": str(PLUGIN_ROOT),
        "project": str(project) if project else None,
        "run": str(run_dir) if run_dir else None,
        "depth": args.depth,
        "checks": [module.NAME for module in modules],
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
        "report": None,
    }

    report_path: Path | None = None
    if project and project.is_dir():
        report_path = run_dir if run_dir and run_dir.is_dir() else project / "Saved" / "LevelBuild" / time.strftime("%Y%m%d-%H%M%S")
        report_path.mkdir(parents=True, exist_ok=True)
        meta["report"] = str(report_path)

    payload = {
        "meta": meta,
        "findings": [
            {"level": f.level, "check": f.check, "message": f.message, "path": f.path} for f in findings
        ],
        "selftest": [{"check": name, "ok": ok, "detail": detail} for name, ok, detail in selftests],
    }

    if report_path:
        (report_path / "report.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        (report_path / "report.md").write_text(render(meta, findings, selftests), encoding="utf-8")

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(render(meta, findings, selftests))

    failed = any(f.level == "must-fix" for f in findings) or any(not ok for _, ok, _ in selftests)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
