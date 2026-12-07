# Corrections: making a repeated level mistake impossible

**How to read:** § Fix at the highest level when a correction repeats; § A check proves itself first when a check is added; § The rule table for keeping rules honest.

| Need | Section |
| --- | --- |
| A correction repeats | § Fix at the highest level that works |
| A check is being added | § A check proves itself first |
| A rule is written, kept or dropped | § The rule table |

## Fix at the highest level that works

A mistake class counts once it has happened twice. Fix the class, not the instance, at the highest level that works, in this order:

1. **The tool.** Make the wrong action impossible: one supported way to do the thing, and the other ways removed, so the wrong call fails instead of quietly doing damage.
2. **A check.** Add a check whose message names what to do instead, and that fails on the real mistake.
3. **The written rule, last**, and only for what no check can settle.

Fix the most frequent class now, one change each.

## A check proves itself first

Every new check fails on a real violation before it is trusted, and the same command runs locally and in the plugin's check tool. An exception goes next to the offending line with a reason and an expiry date.

## The rule table

`references/enforcement-table.md` pairs each rule with what enforces it, one row per rule, and no empty cell. A rule that nothing enforces is written as a judgment call with its reason in the row. A rule is dropped once its mistake cannot happen.
