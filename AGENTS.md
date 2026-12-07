# Agent instructions

This repository is the **level-build-plugin**: one plugin that carries the principles
skill, the tool skills, the check scripts, and the tools that run them.

- The bundled skills are written for any agent app that can load them: no agent app
  name, no project name, no machine-local values. `python scripts/run_checks.py --depth full`
  enforces that, and `--selftest` proves every check fails on its own broken sample.
- Run `python scripts/run_checks.py --depth full --selftest` before every commit. A
  must-fix finding blocks the commit.
- A new check ships with a broken sample under `scripts/fixtures/`. A check that does
  not fail on its sample is not a check yet.
- `local.json` is machine-local and git-ignored; start from `local.example.json`.
  Project configuration lives in the project's own local-only folder and is never
  committed here.
- Read a file before changing it and edit in place: if the topic exists, update that
  passage; if it does not, add it where that kind of content belongs.
- The two human pages (`README.md`, `README-EN.md`) and `DEVLOG.md` are kept in step
  with every change a person would notice.
