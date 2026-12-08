---
name: agent-doctor
disable-model-invocation: true
description: Audit a repository's agent instructions for context hygiene - obsolete, conflicting, redundant or code-inferable rules, and missing non-inferable facts - and recommend what to delete, merge or keep. Use when asked to audit or slim agent docs; PT - "audita as instrucoes dos agentes", "limpa o AGENTS.md", "o CLAUDE.md esta inchado". Never for runtime bugs or code fixes.
---

# Agent Doctor

Audit the instructions agents load in this repository. The default outcome is
**less** text: every always-loaded line costs context on every task, so a rule
must earn its place.

## 1. Find what loads

Search the repository (not the user's profile unless asked) for:

- **Current formats:** `AGENTS.md` (root and nested), `CLAUDE.md`, `CLAUDE.local.md`,
  `.claude/CLAUDE.md`, `.claude/rules/*.md`, `GEMINI.md`,
  `.github/copilot-instructions.md`, `.github/instructions/*.instructions.md`,
  `.cursor/rules/*`, and skill folders (`.claude/skills/`, `.agents/skills/`).
- **Legacy formats:** `.cursorrules`, `.windsurfrules`, `.clinerules`. Report
  them only as migration candidates; never recommend creating them.
- **Context docs:** `GLOSSARY.md` / `GLOSSARY-MAP.md`, `CONTEXT.md` /
  `CONTEXT-MAP.md`, ADRs. Keep their names and purposes.

Note which files load always, which load per directory or path, and which tool
reads which file. Duplicated text across `AGENTS.md`, `CLAUDE.md` and
`GEMINI.md` usually belongs in one file that the others import or point to.

## 2. Classify each rule

| Class | Test | Recommendation |
|---|---|---|
| Obsolete | Names a file, command, tool, path or version that no longer exists | Delete |
| Conflicting | Contradicts another instruction file, the code or the build | Resolve to one; ask only if the code cannot decide |
| Redundant | Repeats another file, or describes default agent behavior ("write clean code", "read before editing") | Delete or keep in one place |
| Inferable | The agent can learn it from the code, `package.json`, project files or tooling config in one read | Delete |
| Bureaucracy | Required documents, announcements or ceremonies with no consumer | Delete |
| Keep | Commands that are not obvious, hard restrictions, domain decisions, environment and deployment facts, known traps | Keep, shortened |

Stale or conflicting rules are higher risk than missing ones. Check claims
against the repository before classifying: open the referenced paths, run
`--help` of named scripts where safe.

## 3. Look for real gaps

Recommend an addition only when an agent would otherwise make a wrong change or
need repeated user guidance: a command that differs from the default, a
safety restriction, a domain rule the code does not show, a trap someone already
hit. Prefer adding a line to an existing file over a new file. Do not recommend
routing documents, maps or indexes by default; suggest one only when the
repository has several contexts an agent demonstrably confuses.

## 4. Report

1. Current state: files found, which load when, approximate size.
2. Findings by class, each with `path:line`, the evidence and the recommendation.
3. Net effect: lines or sections to delete, merge and keep.
4. Open questions, only where the repository cannot answer.

Do not edit files unless the user asks. When implementing, keep changes small,
preserve the project's file names, and never delete a rule whose reason you
cannot verify; list it as a question instead.

## Handoffs

- Implementing the recommended docs? That is a new task; `grill-with-docs` fits domain decisions.
