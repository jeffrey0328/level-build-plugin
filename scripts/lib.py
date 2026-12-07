"""Shared helpers for the level build checks.

When: imported by `run_checks.py` and by every module in `checks/`. Nothing here
knows about a specific project; a check receives the root it should inspect.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

CJK = re.compile(r"[\u4e00-\u9fff]")
ASCII_LETTER = re.compile(r"[A-Za-z]")
FENCE = re.compile(r"^(```|~~~)")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
BACKTICK_PATH = re.compile(
    r"`((?:references|examples|memory|scripts)/[^`<>{}\s]+\.(?:md|py|ps1|sh|json|jsonc|txt))`"
)
# A backticked path may be a pattern (`references/*.md`); a pattern is not a pointer.
GLOB_CHARS = set("*?[]")
H2 = re.compile(r"^##\s+(.+?)\s*$", re.M)

# Values that belong to one machine and must never reach committed content.
MACHINE_LOCAL = [
    (re.compile(r"\b[A-Za-z]:[\\/][\w.\- ]"), "drive-letter path"),
    (re.compile(r"/(?:home|Users)/[\w.\-]+"), "user home path"),
    (re.compile(r"\b(?:localhost|127\.0\.0\.1):\d+"), "local port"),
    (re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]+)"), "token"),
]

# Names of agent apps never appear in the bundled skills: they are written for any
# agent app that can load them.
FORBIDDEN_NAMES = re.compile(
    r"\b(cursor|claude\s*code|claude|codex|gemini|antigravity|copilot|workbuddy|trae|codebuddy)\b",
    re.I,
)

# A pronoun standing in for the user: the norm is "the user" every time.
USER_PRONOUN = re.compile(r"\b(?:he|his|him|himself|she|her)\b|(?<![其另别])[他她](?![人山国乡])", re.I)

TEXT_SUFFIXES = {".md", ".ts", ".py", ".json", ".jsonc", ".txt", ".ps1", ".sh"}
# `fixtures` holds deliberately broken samples; scanning them would report the
# violations they exist to provoke.
SKIP_DIRS = {".git", "node_modules", ".reports", "__pycache__", "fixtures"}


@dataclass
class Context:
    """What a check may learn about the run it is part of."""

    project: Path | None = None
    run_dir: Path | None = None


@dataclass
class Finding:
    """One result of one check. `level` is `must-fix`, `review` or `info`."""

    level: str
    check: str
    message: str
    path: str | None = None


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def frontmatter_block(text: str) -> str:
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[3:end]
    return ""


def frontmatter_field(text: str, field: str) -> str | None:
    """Read one frontmatter field, including a folded (`>-`) block."""
    block = frontmatter_block(text)
    if not block:
        return None
    match = re.search(rf"^{re.escape(field)}:\s*(.*)$", block, re.M)
    if not match:
        return None
    value = match.group(1).strip()
    if value in {">", ">-", "|", "|-"}:
        parts: list[str] = []
        for line in block[match.end():].splitlines():
            if not line.strip():
                if parts:
                    break
                continue
            if line[:1] in {" ", "\t"}:
                parts.append(line.strip())
            else:
                break
        value = " ".join(parts)
    elif len(value) >= 2 and value[0] == '"' and value[-1] == '"':
        value = value[1:-1]
    return value


def strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4:]
    return text


def strip_fences(text: str) -> str:
    out: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def strip_inline_code(text: str) -> str:
    return re.sub(r"`[^`\n]*`", "", text)


def cjk_ratio(text: str) -> float:
    cjk = len(CJK.findall(text))
    letters = len(ASCII_LETTER.findall(text))
    return cjk / (cjk + letters) if cjk + letters else 0.0


def skill_dirs(root: Path) -> list[Path]:
    """Every directory under `<root>/skills` that holds a `SKILL.md`."""
    base = root / "skills"
    found: list[Path] = []
    if not base.is_dir():
        return found
    for path in sorted(base.rglob("SKILL.md")):
        parts = path.relative_to(base).parts
        if any(part in SKIP_DIRS or part.startswith(".") for part in parts):
            continue
        found.append(path.parent)
    return found


def text_files(root: Path) -> list[Path]:
    """Committed text files, minus the ones a machine owns."""
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        if path.name == "local.json":
            continue
        files.append(path)
    return files


def rel(root: Path, path: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def table_rows(text: str, header_pattern: re.Pattern[str]) -> list[list[str]]:
    """Rows of the first markdown table whose header line matches `header_pattern`."""
    lines = strip_fences(text).splitlines()
    for index, line in enumerate(lines):
        if not header_pattern.match(line):
            continue
        rows: list[list[str]] = []
        for candidate in lines[index + 1:]:
            stripped = candidate.strip()
            if not stripped.startswith("|"):
                break
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", cell) for cell in cells if cell):
                continue
            rows.append(cells)
        return rows
    return []
