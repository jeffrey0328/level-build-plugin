/** The slice of the plugin context these commands use. */
export type CommandContext = {
  session: { prompt: (input: Record<string, unknown>) => Promise<unknown> }
}

type CommandEditor = {
  add: (definition: unknown) => void
}

type CommandInvocation = {
  sessionID: string
  prompt: Record<string, unknown>
  delivery: string
}

export function registerCommands(editor: CommandEditor, ctx: CommandContext): void {
  const add = (name: string, description: string, text: string) => {
    editor.add({
      name,
      description,
      execute: async ({ sessionID, prompt, delivery }: CommandInvocation) => {
        await ctx.session.prompt({ ...prompt, sessionID, text, delivery })
      },
    })
  }

  add(
    "level-build",
    "Start level work: load the principles and the matching tool skill, then align the requirements.",
    "Load the skill level-build-principles and the tool skill that matches this task, then align the requirements with the user before touching any level.",
  )
  add(
    "level-build-doctor",
    "Check whether this machine is ready for level building.",
    "Run the level-build doctor tool and report what is ready and what is missing.",
  )
  add(
    "level-build-check",
    "Run the level build checks and report the findings.",
    "Run the level-build check tool at full depth on the current project, then report the findings and where the report was written.",
  )
}
