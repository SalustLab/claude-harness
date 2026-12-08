## Gemini / Antigravity

The rules above are shared with Claude Code and Codex; these lines adapt them to Antigravity and Gemini CLI.

- The harness skills are installed in `~/.agents/skills` (or `<project>/.agents/skills`). Use them when their description fits; read a skill's `references/` only when its `SKILL.md` points there.
- The harness installs no Stop hook here. Before the final answer of a turn that added or changed behavior, run `release-readiness` at the Task level yourself, or state in one line why the change was mechanical.
- Claude-only items in skills (the `Skill` tool, slash commands, `claude -p`, Claude hooks and permission modes) map to the equivalent native tool when one exists; otherwise follow the procedure by hand and say what was adapted.
- Use only the MCP servers this session actually exposes.
