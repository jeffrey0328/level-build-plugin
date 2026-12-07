# Update loop

This skill is the evolving kind (`kind.txt`): the agent may keep improving it from
observed use, and every such write follows this loop. A write the user commands
directly needs only the companion sync in the last step.

## What counts as an observation

- A pitfall: something that went wrong while level work used this skill.
- An implementation that worked and will be needed again.
- A repeated failure of a principle already written in `references/`.

This skill's own wrong or outdated text is not an observation: correct it in place.

## Where a write goes

1. **Record first.** Append the entry to the `## Log` of `memory/pitfalls.md`. Entry
   layout: `### <short title>`, then **Applies to**, **Symptom**, **Cause**, **Do next
   time**, and **Logged** (date) last. Entries stay generic: task kind, observation,
   numbers. Project names, file paths, accounts and other machine- or person-specific
   values stay out.
2. **Steps into the skill.** When a record can be written as ordered steps for one
   task — what to do first, what next, how to tell it is done — write those steps into
   the fitting `references/*.md` section and mark the record as turned into steps,
   naming where. What cannot be written as steps stays a record.
3. **Distil.** When the log shows a pattern, update the `## Distilled` section of
   `memory/pitfalls.md`.
4. **Companions.** After any change to `SKILL.md`, `references/` or `examples/`: check
   that `README.md` and `README-EN.md` still describe the skill, add a `DEVLOG.md`
   entry (what changed / why / which files), and update `references/cross-reference.md`
   when files or cited `##` headings were added, renamed, moved or deleted.

## Tell the user after each agent-driven update

End the turn with three lines: the bar this write applies, what was observed, and
which files or bullets changed.
