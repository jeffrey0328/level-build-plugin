import { spawn } from "node:child_process"
import { existsSync } from "node:fs"
import { createConnection } from "node:net"
import { join } from "node:path"
import { loadConfig, pluginRoot } from "./config"

/** The slice of the plugin context these tools use. */
export type PluginContext = {
  location: { directory: string }
  skill: { reload: () => Promise<void> }
  mcp: { reload: () => Promise<void> }
}

type ToolEditor = {
  namespace: (namespace: { name: string; description: string }) => void
  add: (tool: unknown) => void
}

type ToolInput = {
  execute: (input: Record<string, unknown>, context: { signal?: AbortSignal }) => Promise<{ content: string }>
}

type RunResult = { code: number | null; out: string }

function runCommand(
  command: string,
  args: string[],
  options: { cwd?: string; timeoutMs?: number; signal?: AbortSignal } = {},
): Promise<RunResult> {
  return new Promise((resolve) => {
    let out = ""
    let settled = false
    let timer: ReturnType<typeof setTimeout> | undefined
    const finish = (code: number | null) => {
      if (settled) return
      settled = true
      if (timer) clearTimeout(timer)
      resolve({ code, out })
    }
    const child = spawn(command, args, { cwd: options.cwd, signal: options.signal })
    timer = setTimeout(() => child.kill(), options.timeoutMs ?? 20000)
    child.stdout?.on("data", (chunk) => {
      out += String(chunk)
    })
    child.stderr?.on("data", (chunk) => {
      out += String(chunk)
    })
    child.on("error", (error) => {
      out += `${String(error)}\n`
      finish(null)
    })
    child.on("close", (code) => finish(code))
  })
}

function looksLikePath(value: string): boolean {
  return value.includes("\\") || value.includes("/") || /^[A-Za-z]:/.test(value)
}

function tcpReachable(url: string, timeoutMs = 1500): Promise<boolean> {
  let host: string
  let port: number
  try {
    const parsed = new URL(url)
    host = parsed.hostname
    port = Number(parsed.port || (parsed.protocol === "https:" ? 443 : 80))
  } catch {
    return Promise.resolve(false)
  }
  return new Promise((resolve) => {
    const socket = createConnection({ host, port })
    const done = (reachable: boolean) => {
      socket.destroy()
      resolve(reachable)
    }
    socket.setTimeout(timeoutMs)
    socket.once("connect", () => done(true))
    socket.once("timeout", () => done(false))
    socket.once("error", () => done(false))
  })
}

function firstLine(text: string): string {
  return text.split(/\r?\n/).find((line) => line.trim() !== "")?.trim() ?? ""
}

async function doctor(ctx: PluginContext, projectDir: unknown): Promise<string> {
  // Refresh first: skills and the bridge entry added since the host started are picked up here.
  await ctx.skill.reload().catch(() => {})
  await ctx.mcp.reload().catch(() => {})

  const from = typeof projectDir === "string" && projectDir.trim() !== "" ? projectDir : ctx.location.directory
  const config = loadConfig(from)
  const lines: string[] = ["Level build doctor", ""]

  lines.push(
    config.projectRoot
      ? `Project root: ${config.projectRoot} (searched from ${config.searchedFrom})`
      : `Project root: NOT FOUND (searched from ${config.searchedFrom} for a *.uproject file)`,
  )
  lines.push("")
  lines.push("Config layers (the project layer overrides the global one, key by key):")
  for (const layer of config.layers) {
    lines.push(`  ${layer.layer}: ${layer.path} — ${layer.exists ? "present" : "missing"}`)
  }

  const notReady: string[] = []
  const describe = (key: string, neededFor: string, status: string, ready: boolean) => {
    const value = config.values[key]
    const origin = config.source[key] ? ` [${config.source[key]}]` : ""
    lines.push(`  ${key}: ${value ? `${value}${origin} — ${status}` : `not set — needed for ${neededFor}`}`)
    if (!ready) notReady.push(`${key} (${neededFor})`)
  }

  lines.push("")
  lines.push("Keys:")

  const engine = config.values.engine_cmd
  if (engine) {
    const ready = !looksLikePath(engine) || existsSync(engine)
    describe("engine_cmd", "headless editor runs", ready ? "file exists" : "file NOT found", ready)
  } else {
    describe("engine_cmd", "headless editor runs", "", false)
  }

  const bridge = config.values.bridge_url
  if (bridge) {
    const reachable = await tcpReachable(bridge)
    describe("bridge_url", "work in the running editor", reachable ? "reachable" : "NOT reachable", reachable)
  } else {
    describe("bridge_url", "work in the running editor", "", false)
  }

  const server = config.values.bridge_server
  lines.push(`  bridge_server: ${server ? `${server} [${config.source.bridge_server}]` : "not set — defaults to unreal-mcp"}`)

  const python = config.values.python
  if (python) {
    const probe = await runCommand(python, ["--version"], { timeoutMs: 15000 })
    const ready = probe.code === 0
    describe("python", "running the checks", ready ? firstLine(probe.out) : "does not run", ready)
  } else {
    const probe = await runCommand("python", ["--version"], { timeoutMs: 15000 })
    const ready = probe.code === 0
    lines.push(`  python: not set — falling back to "python" on PATH — ${ready ? firstLine(probe.out) : "not found"}`)
    if (!ready) notReady.push("python (running the checks)")
  }

  const houdini = config.values.houdini_hython
  if (houdini) {
    const ready = !looksLikePath(houdini) || existsSync(houdini)
    describe("houdini_hython", "procedural asset generation", ready ? "file exists" : "file NOT found", ready)
  } else {
    describe("houdini_hython", "procedural asset generation", "", false)
  }

  lines.push("")
  if (config.projectRoot) {
    const info = await runCommand("p4", ["info"], { cwd: config.projectRoot, timeoutMs: 20000 })
    if (info.code !== 0) {
      lines.push("Perforce: p4 is not available or this folder is not a workspace")
    } else {
      const client = /Client name:\s*(.+)/.exec(info.out)?.[1]?.trim()
      const root = /Client root:\s*(.+)/.exec(info.out)?.[1]?.trim()
      lines.push(`Perforce: workspace ${client ?? "unknown"}${root ? ` rooted at ${root}` : ""}`)
    }
  } else {
    lines.push("Perforce: not checked (no project root)")
  }

  lines.push("")
  const checksReady = Boolean(config.projectRoot) && !notReady.some((entry) => entry.startsWith("python"))
  lines.push(checksReady ? "Verdict: READY to run the checks." : "Verdict: NOT READY to run the checks.")
  if (notReady.length > 0) {
    lines.push("Not ready:")
    for (const entry of notReady) lines.push(`  - ${entry}`)
  }
  return lines.join("\n")
}

async function runChecks(
  ctx: PluginContext,
  input: Record<string, unknown>,
  signal: AbortSignal | undefined,
): Promise<string> {
  const from = typeof input.project_dir === "string" && input.project_dir.trim() !== "" ? input.project_dir : ctx.location.directory
  const config = loadConfig(from)
  if (!config.projectRoot) {
    return `No game project found from ${config.searchedFrom}. Run this from inside the project folder, or pass project_dir.`
  }
  const python = config.values.python || "python"
  const script = join(pluginRoot, "scripts", "run_checks.py")
  const args = [script, "--project", config.projectRoot, "--depth", input.depth === "quick" ? "quick" : "full"]
  if (input.selftest === true) args.push("--selftest")
  const result = await runCommand(python, args, { cwd: pluginRoot, timeoutMs: 600000, signal })
  return `${result.out}\n(exit code ${result.code})`
}

export function registerTools(editor: ToolEditor, ctx: PluginContext): void {
  editor.namespace({
    name: "level-build",
    description: "Level building: environment doctor and checks",
  })

  const doctorTool: ToolInput = {
    execute: async (input) => ({ content: await doctor(ctx, input.project_dir) }),
  }
  editor.add({
    name: "doctor",
    description:
      "Check whether this machine is ready for level building: locate the game project, read the plugin's configuration layers, test the editor bridge, the headless editor, Python and Perforce, and refresh the plugin's registered skills. Run it before the first level change of a session and whenever something looks off.",
    input: {
      type: "object",
      properties: {
        project_dir: { type: "string", description: "Directory to search from. Defaults to the session's directory." },
      },
      additionalProperties: false,
    },
    options: { namespace: "level-build", codemode: true },
    execute: doctorTool.execute,
  })

  editor.add({
    name: "check",
    description:
      "Run this plugin's checks and write the report under the project's Saved/LevelBuild folder. Run it before reporting a level change, and before committing to this plugin's repository. Set selftest to prove every check fails on its own broken sample.",
    input: {
      type: "object",
      properties: {
        project_dir: { type: "string", description: "Directory to search from. Defaults to the session's directory." },
        depth: { type: "string", enum: ["quick", "full"], description: "Defaults to full." },
        selftest: { type: "boolean", description: "Also prove every check fails on its broken sample." },
      },
      additionalProperties: false,
    },
    options: { namespace: "level-build", codemode: true },
    execute: async (input, context) => ({ content: await runChecks(ctx, input, context?.signal) }),
  })
}
