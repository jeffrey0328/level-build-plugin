import { existsSync, readFileSync, readdirSync } from "node:fs"
import { dirname, join, resolve } from "node:path"
import { fileURLToPath } from "node:url"

/** Root of this plugin on disk (the directory that holds `src/`, `skills/`, `scripts/`). */
export const pluginRoot = dirname(dirname(fileURLToPath(import.meta.url)))

/** Keys a machine may configure. Project values override the global ones key by key. */
export const CONFIG_KEYS = ["engine_cmd", "bridge_url", "bridge_server", "python", "houdini_hython"] as const

export type ConfigLayer = {
  layer: "global" | "project"
  path: string
  exists: boolean
}

export type Config = {
  /** Directory that holds the `.uproject` file, or null when the session is outside a game project. */
  projectRoot: string | null
  searchedFrom: string
  layers: ConfigLayer[]
  values: Record<string, string>
  /** Which layer supplied each key. */
  source: Record<string, string>
}

function readJson(path: string): Record<string, unknown> | null {
  try {
    if (!existsSync(path)) return null
    const parsed: unknown = JSON.parse(readFileSync(path, "utf8"))
    if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) return null
    return parsed as Record<string, unknown>
  } catch {
    return null
  }
}

/** Walk up from `from` until a directory holds a `.uproject` file. */
export function findProjectRoot(from: string): string | null {
  let dir = resolve(from)
  for (;;) {
    try {
      if (readdirSync(dir).some((name) => name.toLowerCase().endsWith(".uproject"))) return dir
    } catch {
      return null
    }
    const parent = dirname(dir)
    if (parent === dir) return null
    dir = parent
  }
}

/**
 * Per-project configuration lives in the project's own local-only folder, which the
 * project's ignore file already excludes from version control and from packaging.
 */
export function projectConfigPath(projectRoot: string): string {
  return join(projectRoot, "LocalFile", "level-build", "local.json")
}

export function loadConfig(from: string): Config {
  const projectRoot = findProjectRoot(from)
  const globalPath = join(pluginRoot, "local.json")
  const layers: ConfigLayer[] = [{ layer: "global", path: globalPath, exists: existsSync(globalPath) }]
  if (projectRoot) {
    const path = projectConfigPath(projectRoot)
    layers.push({ layer: "project", path, exists: existsSync(path) })
  }

  const values: Record<string, string> = {}
  const source: Record<string, string> = {}
  for (const layer of layers) {
    const data = readJson(layer.path)
    if (!data) continue
    for (const key of CONFIG_KEYS) {
      const value = data[key]
      if (typeof value === "string" && value.trim() !== "") {
        values[key] = value.trim()
        source[key] = layer.layer
      }
    }
  }

  return { projectRoot, searchedFrom: resolve(from), layers, values, source }
}
