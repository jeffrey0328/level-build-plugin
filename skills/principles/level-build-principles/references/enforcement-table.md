# Enforcement table

Each rule this plugin states, and what enforces it. The `enforcement_table` check
fails when a row has no enforcement cell, and when a row names no mechanism without
recording why in the same row. A check is named by its module name; the modules live
in the plugin's checks folder.

| Rule | Enforced by | Why |
| --- | --- | --- |
| The workflow runs in order, and execution makes no decisions | judgment call | Order and scope are choices; the user sees the plan and the hand-over and rejects a run that skipped a stage |
| A file that already exists is copied into the run folder before the first write | check `run_evidence` | A read-back whose target is an existing project file must record a backup copy that exists |
| Every change carries a read-back of the real file | check `run_evidence` | The run folder must hold `readback.json` with a target, both tools, and items whose expected and actual values agree |
| Evidence and the check report live in the run folder | check `run_evidence` | The check tool writes its report into the run folder it was given |
| Nothing is submitted to version control by a run | judgment call | No tool this plugin ships submits; a submission is the user's own action after acceptance |
| An unwritten standard is a question, not a decision | judgment call | The agent stops and asks; check `project_standards` reports unregistered standards as not covered, so a report never reads as full compliance |
| Every rule names what enforces it | check `enforcement_table` | A row without an enforcement cell fails; a row that names no mechanism fails unless it records why |
| The project's own scene standards are decided by a check that exists | check `project_standards` | A registered standard that names a check which does not exist fails |
| Bundled skills keep their shape, their pointers and their cross-reference map | checks `skill_shape` and `cross_references` | Required files, thin hub, linked README pair, resolving pointers, complete cross-reference map |
| Committed content carries no machine-local values | check `committed_hygiene` | Drive letters, home paths, local ports and tokens fail |
| A new check fails on a real violation before it is trusted | the check runner's `selftest` | It runs every check against its own broken sample and fails when one does not fail there |
