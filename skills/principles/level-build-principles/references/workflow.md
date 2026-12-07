# Workflow: from a request to an accepted level change

**How to read:** § Order for the stages; § Stages for what each stage owes; § Splitting for how work is cut; § Stop conditions for when a stage is not finished.

| Need | Section |
| --- | --- |
| The order of the work | § Order |
| What each stage owes | § Stages |
| Cutting work into steps | § Splitting |
| When a stage is not finished | § Stop conditions |

## Order

Align the requirements → settle the decisions → split into steps → execute one step at a time → check → hand over for acceptance.

No stage starts before the one before it is finished. A stage that cannot finish stops the work and says why.

## Stages

1. **Align the requirements.** The agent starts the questioning and leads with what it knows about level building: what the space is for, what the player must be able to do in it, what already exists, what must not move. Restate the requirement in the user's words before acting on it.
2. **Settle the decisions.** List every decision execution would otherwise make — which file is edited, which tool route, naming, budgets, what counts as done — and ask the ones that are the user's, in one round of cards. Technical details the agent settles itself and records. The goal: execution makes no decisions.
3. **Split.** Cut the work into as many small steps as possible that need no judgment, and as few as possible that do. Every step names what it changes and how it is read back.
4. **Execute, one step at a time.** Take a step, finish it, read it back, then take the next. Before a step whose undo is not obvious, make it reversible first (`references/reversibility.md`).
5. **Check.** Run the plugin's check tool on the run folder and prove the change on the real file (`references/verification.md`). What no script can settle is judged by the reviewer on the evidence.
6. **Hand over.** Report what changed, which tool made each change, what was read back, and where the evidence is. The user accepts or rejects; a rejection is feedback: record it, redo the step, check again.

## Splitting

- A step is **pure execution** when a read-back settles right or wrong: place these actors at these transforms, run this job, export this list. Write its read-back before running it.
- A step needs **judgment** when the answer depends on the situation: composition, sightlines, mood, anything a written standard does not settle. Keep these few, and settle them before the pure steps that depend on them.
- Steps that write the same file run in sequence, never in parallel: two writers on one binary level lose one of the writes.

## Stop conditions

- A decision the task and the written standards do not settle → stop and ask (`references/judgment.md`).
- A read-back contradicts what the step was supposed to do → stop, restore or fix before the next step.
- The file cannot be written (not checked out, locked, or owned by another session) → stop; nothing changed.
- Two rounds of a step failed for the same reason → stop and report; a third attempt is not a plan.
