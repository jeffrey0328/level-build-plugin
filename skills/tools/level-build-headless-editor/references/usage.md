# Running the editor without a window

**How to read:** § The command line for how a run is started; § Reading the result for what comes back; § Before a run that writes for the setup; § What this skill does not know for the limits.

| Need | Section |
| --- | --- |
| Starting a run | § The command line |
| What comes back | § Reading the result |
| A run that writes | § Before a run that writes |
| Limits | § What this skill does not know |

## The command line

A headless run starts the editor's command-line executable with the project file, a
commandlet, and the common arguments the project's own tooling uses:

```text
<engine_cmd> <project>.uproject -run=<Commandlet> <commandlet arguments> -stdout -FullStdOutLogOutput -unattended -nosplash -AbsLog="<log>"
```

- `<engine_cmd>` is the `engine_cmd` value from the plugin's configuration; the doctor tool reports whether that file exists.
- The project's own scripts find the engine from the project file's engine association and the registry, and expect the executable at `<engine root>/Engine/Binaries/Win64/UnrealEditor-Cmd.exe`. This plugin does not search the registry: the configured path is the only source.
- A Python script runs as a commandlet with its own arguments, the way the project's audio sync tool starts it: `-run=pythonscript -script=<script.py> --config=<config.json>`, plus `-nullrhi` when no rendering is needed.
- A very long argument list goes into a file passed with `-CmdLineFile=<file>`, which the project's cook validation uses to stay under the command-line length limit.
- `-nop4` keeps the editor from talking to version control; the project's cook run uses it. This plugin never submits, and a run that writes a level still needs its backup copy.

## Reading the result

- Wait for the process to exit. The exit code says whether the commandlet finished; the log written by `-AbsLog` says what it did.
- An exit code of 0 is not a read-back. After a run that changed something, read the changed values back — through a second headless run that only reads, or through the editor bridge — and record them in the run's `readback.json`.
- Keep the log in the run folder: it is evidence of what ran.

## Before a run that writes

1. Run the plugin's doctor tool: project root, engine path, Python.
2. Create the run folder and copy the file the run will change (the reversibility reference of the principles skill).
3. Make sure no open editor session owns that level. A headless run and an open editor writing the same file lose one of the writes.
4. Run one job at a time on one file.

## What this skill does not know

The commandlet or Python script that does a given job is the project's own: find it
in the project's tools folder, or ask. Do not write engine API calls from memory — a
call that does not exist fails late, after the level was already opened.
