import { existsSync, readFileSync, readdirSync, statSync } from "node:fs"
import { join } from "node:path"
import { pluginRoot } from "./config"

/** One bundled skill, in the shape the host's skill registry accepts. */
export type BundledSkill = {
  id: string
  name: string
  description?: string
  autoinvoke: boolean
  /** Absolute path of the skill's `SKILL.md`; the host resolves the skill's own files from here. */
  path: string
  /** The `SKILL.md` body without frontmatter. */
  content: string
}

function parseFrontmatter(text: string): { fields: Record<string, string>; body: string } {
  if (!text.startsWith("---")) return { fields: {}, body: text }
  const end = text.indexOf("\n---", 3)
  if (end === -1) return { fields: {}, body: text }
  const block = text.slice(3, end)
  const body = text.slice(end + 4).replace(/^\r?\n/, "")
  const fields: Record<string, string> = {}
  const lines = block.split(/\r?\n/)
  for (let index = 0; index < lines.length; index++) {
    const match = /^([A-Za-z0-9_./-]+):\s*(.*)$/.exec(lines[index])
    if (!match) continue
    const key = match[1]
    let value = match[2].trim()
    if (value === ">" || value === ">-" || value === "|" || value === "|-") {
      const parts: string[] = []
      for (let next = index + 1; next < lines.length; next++) {
        if (/^\s+\S/.test(lines[next])) parts.push(lines[next].trim())
        else break
      }
      value = parts.join(" ")
    } else if (value.length >= 2 && value.startsWith('"') && value.endsWith('"')) {
      value = value.slice(1, -1)
    }
    fields[key] = value
  }
  return { fields, body }
}

function collectSkillDirs(dir: string, depth: number, out: string[]): void {
  if (depth > 6) return
  let entries: string[]
  try {
    entries = readdirSync(dir)
  } catch {
    return
  }
  for (const name of entries) {
    if (name.startsWith(".") || name === "node_modules") continue
    const full = join(dir, name)
    let stats
    try {
      stats = statSync(full)
    } catch {
      continue
    }
    if (!stats.isDirectory()) continue
    // A directory that holds SKILL.md is one skill; the host never looks inside it for more.
    if (existsSync(join(full, "SKILL.md"))) out.push(full)
    else collectSkillDirs(full, depth + 1, out)
  }
}

/**
 * Read every bundled skill from disk. Called inside the registration transform, so a
 * reload picks up edited, added and removed skills without restarting the host.
 */
export function collectSkills(): BundledSkill[] {
  const dirs: string[] = []
  collectSkillDirs(join(pluginRoot, "skills"), 0, dirs)

  const skills: BundledSkill[] = []
  for (const dir of dirs.sort()) {
    const path = join(dir, "SKILL.md")
    let text: string
    try {
      text = readFileSync(path, "utf8")
    } catch {
      continue
    }
    const { fields, body } = parseFrontmatter(text)
    const id = dir.split(/[\\/]/).pop() ?? dir
    const manualOnly =
      fields["disable-model-invocation"] === "true" || fields["metadata.opencode/autoinvoke"] === "false"
    skills.push({
      id,
      name: fields.name || id,
      description: fields.description,
      autoinvoke: !manualOnly,
      path,
      content: body,
    })
  }
  return skills
}
