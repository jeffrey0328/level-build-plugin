import { Plugin } from "@opencode/plugin"
import { registerCommands } from "./commands"
import { loadConfig } from "./config"
import { collectSkills } from "./register-skills"
import { registerTools } from "./tools"

export default Plugin.define({
  id: "level-build",
  async setup(ctx) {
    // Bundled skills register themselves, so one plugin entry is the whole installation.
    await ctx.skill.transform((editor) => {
      for (const skill of collectSkills()) editor.add(skill)
    })

    // The editor bridge comes from the project's configuration when the user has not
    // configured that server themselves; an existing entry always wins.
    await ctx.mcp.transform((editor) => {
      const config = loadConfig(ctx.location.directory)
      const url = config.values.bridge_url
      if (!url) return
      const name = config.values.bridge_server || "unreal-mcp"
      if (editor.get(name)) return
      editor.set(name, { type: "remote", url })
    })

    await ctx.tool.transform((editor) => {
      registerTools(editor, ctx)
    })

    await ctx.command.transform((editor) => {
      registerCommands(editor, ctx)
    })
  },
})
