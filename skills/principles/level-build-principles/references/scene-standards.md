# Scene standards: the project's own rules

Where the project's own scene standards are registered. This table ships empty on
purpose: the plugin does not guess a project's art or technical rules.

**How to read:** § How to register for adding a standard; § What a row carries for the columns; § An empty table is not a pass for what an unregistered standard means.

| Need | Section |
| --- | --- |
| Adding a standard | § How to register |
| What a row carries | § What a row carries |
| What an unregistered standard means | § An empty table is not a pass |

## How to register

Add one row per standard to the table below and keep the header as it is: the
`project_standards` check reads it. A standard longer than one line gets its own `##`
section under the table, and the row's Notes names that section.

| Standard | Check | Notes |
| --- | --- | --- |

## What a row carries

| Column | Content |
| --- | --- |
| `Standard` | the rule in one sentence, in the project's own words |
| `Check` | the module name of a check in the plugin's checks folder that decides it, or `judgment` when a person decides |
| `Notes` | what the check reads, or what the reviewer looks at |

Registering a standard that needs a new check: write the check module, add its broken
sample in the plugin's fixtures folder, then add the row. While the row names a check
that does not exist, the check fails.

## An empty table is not a pass

While the table has no rows, every report lists the project's own rules as not
covered, and the agent treats any standard that is not listed here as unwritten: it
asks instead of deciding (`references/judgment.md`).
