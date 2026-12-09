# Bridge tool map

Which advertised bridge tool does what in this project, and what it can read back.
A row is added only after the tool has been called and its result read back in a
real run. An empty table means nothing has been confirmed yet.

| Bridge tool | What it changes | What it reads back | Confirmed on |
| --- | --- | --- | --- |
| `editor_state` | Nothing (read-only) | Engine version, project name, current level, actor count; compare the project with the session's project before trusting any read | 2026-12-09 |
| `execute_python` | Runs Python in the editor | The value of an evaluated expression; statement-mode log output comes back empty, so multi-step code runs as exec inside one expression | 2026-12-09 |
