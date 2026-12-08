## Codex

The rules above are shared with Claude Code; these lines adapt them to Codex.

- The harness skills are installed as native Codex skills (`~/.agents/skills` or
  `<project>/.agents/skills`). Use them when their description fits; read a skill's
  `references/` only when its `SKILL.md` points there.
- The harness installs no Stop hook for Codex. Before the final answer of a turn
  that added or changed behavior, run `release-readiness` at the Task level
  yourself, or say in one line why the change was mechanical.
- Claude-only items in skills (the `Skill` tool, slash commands, `claude -p`,
  Claude hooks and permission modes) map to the equivalent Codex tool when one
  exists; otherwise follow the procedure by hand and say what was adapted.
- MCP servers are configured per Codex profile or project; use only the ones this
  session actually exposes.
