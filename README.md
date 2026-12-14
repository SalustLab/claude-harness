# claude-harness

My portable development harness for Claude Code: fourteen reusable skills, a small
instruction file and an agent-friendly installer. Clone it, ask your agent to
review and apply it to a project or user profile, and keep your existing setup.

No API keys, paid MCPs, plugins, model presets or permission overrides are
needed. The core installer uses **Python 3.10+ and its standard library** on
Windows, macOS and Linux. Claude Code must be installed separately.

## Install with an agent

```sh
git clone https://github.com/SalustLab/claude-harness.git
cd claude-harness
```

Open this checkout with your agent and send:

> Read AGENTS.md and docs/INSTALL.md. Inspect my existing setup and install this
> harness into the project at `<absolute project path>`. Preview the changes,
> preserve my instructions and skills, apply the conflict-free plan, and verify
> the result. Do not change permissions or install optional integrations.

Em português:

> Leia AGENTS.md e docs/INSTALL.md. Inspecione minha configuração e instale este
> harness no projeto em `<caminho absoluto do projeto>`. Mostre a prévia,
> preserve minhas instruções e skills, aplique o plano sem conflitos e verifique
> o resultado. Não altere permissões nem instale integrações opcionais.

For all projects, ask explicitly for a **user-level installation** instead.
Agents other than Claude can perform the installation; the installed paths and
discovery conventions target Claude Code, not every agent product.

## Install directly

```sh
# Preview only; the target project must already exist.
python scripts/install.py --project /path/to/project

# Apply, then verify. A conflict aborts the whole install without changing files.
python scripts/install.py --project /path/to/project --apply
python scripts/install.py --project /path/to/project --check

# Alternatively, install into the current user's Claude configuration.
python scripts/install.py --user
python scripts/install.py --user --apply
python scripts/install.py --user --check
```

For Codex (user scope), add `--codex`: skills go to `~/.agents/skills`, the rules
to a managed block in `$CODEX_HOME/AGENTS.md` (default `~/.codex`), with the same
preview, `--apply` and `--check` steps. With `--codex`, `--config-dir` sets
`$CODEX_HOME`. Codex gets thirteen skills (`skill-creator` is Claude-specific eval
tooling and Codex ships its own) and no hook; the closing gate is an instruction
there.

For Antigravity (user scope), add `--gemini`: it shares the same thirteen
skills in `~/.agents/skills` and writes the managed rule block to
`$GEMINI_CONFIG_DIR/GEMINI.md` (default `~/.gemini/config`, Antigravity's global
rules), with no hook or MCP changes. With `--gemini`, `--config-dir` sets that
folder; Gemini CLI reads its global rules from `~/.gemini/GEMINI.md`, so pass
`--config-dir ~/.gemini` there (untested here).

Use quoted paths with spaces. On Windows, `py -3` can replace `python`; on
macOS/Linux the command may be `python3`. `--user` respects `CLAUDE_CONFIG_DIR`;
`--config-dir PATH` provides an explicit override for user scope.

Restart Claude Code and check `/skills`. Upgrading from the router-based version? See [the migration guide](docs/MIGRATION.md) and [CHANGELOG.md](CHANGELOG.md). Read [the installation guide](docs/INSTALL.md)
for collisions, upgrades, backup recovery, removal and optional tools.

## Included workflows

| Skill | Purpose | Original source |
|---|---|---|
| `diagnose` | Reproduce, minimise and investigate an unclear bug. | [Matt Pocock: diagnosing-bugs](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) |
| `brainstorming` | Resolve open product/design choices without reopening settled requirements. | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/brainstorming) |
| `grill-with-docs` | Stress-test domain decisions and maintain glossaries/ADRs when useful. | [Matt Pocock](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs) |
| `improve-codebase-architecture` | Identify grounded structural improvements. | [Matt Pocock](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture) |
| `agent-doctor` | Manual `/agent-doctor`: find obsolete, conflicting, redundant or inferable agent instructions to delete. | Original |
| `diff-review` | Review a diff, commit, branch or revision on two axes: standards and specification. | [Matt Pocock: code-review](https://github.com/mattpocock/skills/tree/4ae2317ddb22/skills/engineering/code-review) |
| `security-audit` | Trace untrusted input on sensitive surfaces and report confirmed vulnerabilities. | [Sentry: security-review](https://github.com/getsentry/skills/tree/e94f22214528/skills/security-review), [OWASP Cheat Sheets](https://cheatsheetseries.owasp.org/) |
| `web-design-guidelines` | Static UI/UX and accessibility review of web interface code. | [Vercel Labs](https://github.com/vercel-labs/agent-skills/tree/1a2c79d4e6c4/skills/web-design-guidelines), [rules](https://github.com/vercel-labs/web-interface-guidelines/tree/434b7f913646) |
| `release-readiness` | Check with evidence whether a task is done and whether changes are ready to deliver. | Original |
| `skill-scanner` | Audit an external skill before importing or updating it. | [Sentry](https://github.com/getsentry/skills/tree/e94f22214528/skills/skill-scanner) |
| `skill-creator` | Create, validate and evaluate skills with this harness's conventions. | [Anthropic](https://github.com/anthropics/skills/tree/2c5958ecac7c/skills/skill-creator) |
| `prompt-engineer` | Manual `/prompt-engineer`: write, diagnose or adapt a prompt for another agent. Drafting stays read-only. | Original |
| `handoff` | Manual `/handoff`: compact the conversation into a handoff document for another agent, naming skills in a runtime-neutral way. | [Matt Pocock](https://github.com/mattpocock/skills/tree/adadb05629fd/skills/productivity/handoff) |
| `text-humanizer` | Manual `/text-humanizer`: rewrite or audit AI-generated prose so it reads like natural, grounded human writing. | [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) |

For example, invoke `/prompt-engineer` to "write a prompt for Codex to audit
the local diff" or "adapte este prompt do Claude Code para o Gemini".
It returns the prompt and leaves the audit to the recipient. See the
[evaluation cases and comparison guide](docs/PROMPT-ENGINEER-EVALS.md).

The adapted skills differ from their upstream versions.
The harness reuses the project's language, conventions and authorization.
Skills can be selected automatically or invoked explicitly. They are guidance,
not enforcement of permissions or a guarantee of correct agent behavior.

## Recommended plugin: Ponytail

[Ponytail](https://github.com/DietrichGebert/ponytail) (MIT) is an optional,
recommended Claude Code plugin, not copied here. It keeps the
simplest-complete-change discipline on while code is written and adds `/ponytail-review`,
`/ponytail-audit` and `/ponytail-debt`. In a small A/B on implementation evals
(10 runs each) it kept the pass rate at 10/10 while cost fell from US$ 2.23 to
US$ 1.49, turns from 107 to 82 and diff lines from 230 to 170; see
[docs/EVIDENCE.md](docs/EVIDENCE.md) for method and limits. The file installer
never touches plugins. Ask your agent, after you
confirm:

> Read docs/INSTALL.md, section "Ponytail plugin", and install Ponytail for me.

or run it yourself:

```sh
claude plugin marketplace add DietrichGebert/ponytail
claude plugin install ponytail@ponytail --scope user
```

Restart Claude Code and run `/ponytail-help`. Review the plugin first: it runs
session hooks and keeps a local task ledger by default.

## Recommended MCP servers

The harness works without MCP servers, but two of them pair well with the skills.
They are recommendations only: the installer never adds or configures them.

| MCP | Use it for | Pairs with |
|---|---|---|
| [Context7](https://github.com/upstash/context7) | Current, version-specific documentation for libraries, frameworks, SDKs and CLIs, so decisions do not rely on stale training data. | `diagnose`, `brainstorming`, `security-audit` and `diff-review` whenever a change depends on external framework or library behavior. |
| [REA](https://github.com/morluto/rea) | Reverse engineering of native binaries, managed assemblies, Android/Apple apps, web bundles and runtimes, with evidence attached to each result. | `diagnose` when the source is missing or incomplete, `security-audit` for compiled dependencies, `skill-scanner` for bundled binaries or minified scripts. |

```sh
claude mcp add --scope user --transport http context7 https://mcp.context7.com/mcp
claude mcp add --scope local rea -- npx -y rea-agents@6.3.0 mcp
```

Context7 also documents a no-MCP mode: `npx ctx7 setup --cli` installs a
`find-docs` skill that calls the `ctx7` CLI (Node.js 22.13+, OAuth sign-in);
see its [CLI docs](https://github.com/upstash/context7/blob/master/docs/clients/cli.mdx).
Either mode serves the harness; pick one, not both.

REA needs Node.js. On native Windows, wrap the command as
`cmd /c npx -y rea-agents@6.3.0 mcp`. The version stays pinned on purpose:
`rea-agents` 7.0.0 is published but was not reviewed for this harness;
move the pin only after reading its changes and testing it. Add REA at local
or project scope in the projects that need reverse engineering. Context7 works without a key; an API key
from its dashboard (`--header "CONTEXT7_API_KEY: <key>"`) raises rate limits.
Keep keys in your own configuration, never in this repository. Review each
server's documentation and license before installing, and run reverse
engineering only on artifacts you own or are authorized to analyze.

When a server is unavailable, fall back to official documentation,
installed packages and local sources, and reports the lookup as not performed.

## What gets installed

```text
<project>/.claude/          # or the user config directory
  CLAUDE.md                # managed block; existing text stays outside it
  skills/<name>/           # skill instructions, references, helpers and licenses
  hooks/task-gate.py       # Stop hook for the closing Task gate (Python, no model call)
  settings.json            # user scope: the Stop hook entry is merged in, other keys kept
  settings.local.json      # project scope: same entry, kept out of shared project settings
  .harness-backups/         # only when existing files change; ignored by Git
```

Existing MCPs, plugins, model choices, credentials and unrelated skills are left
alone. The only settings change is one `Stop` hook entry that runs
`hooks/task-gate.py`: when a turn edited files (directly, via a shell write, or
inside a subagent spawned in that turn) and `release-readiness` has not run
since, it asks once for the closing Task gate. It reads the session transcript,
calls no model and never blocks twice in a row. It is a best-effort reminder,
not an absolute guarantee: edits made by arbitrary Python/Node scripts,
formatters/code generators, file-mutating Git commands other than `git apply`,
or async subagents that finish after the turn stops are not detected.
Files of retired skills and helpers are removed with a backup only when they still hold bytes this harness shipped; changed ones are conflicts, and files it never shipped stay. There is no command that snapshots your profile back into
this public repository.

## Context budget and validation

Measured on Claude Code CLI (`-p`, Sonnet, median of 3 runs with zero spread via `scripts/measure-context.ps1`):

- **Retired-skills measurement (before `prompt-engineer`):** startup overhead over the clean platform stays flat at about `3.6k` first-request API tokens (`3,638 → 3,596`); `CLAUDE.md` grows `1.3k → 1.6k` with the rules it absorbed and the skill listing shrinks `2.0k → 1.7k` (9 model-invocable skills). Isolated evals: skill `37/38 → 38/38` (`5.37M → 5.34M` tokens), behavioral `14/14 → 14/14` (`3.20M → 2.96M`).
- **Harness startup overhead (versioned payload, router removal release):** `4.3k → 3.4k` tokens (`/context` delta over clean platform: `1.3k` `CLAUDE.md` + `2.1k` listing for 11 model-invocable skills; `+3.6k` first-request API tokens). Removing the 220-line router also eliminates its per-task load.
- **Task consumption (isolated evals, 2 runs each):** skill evals dropped from `6.11M` to `5.22M` tokens (`−14.5%`, `$7.65 → $6.50`, `35/38 → 37/38`), and behavioral evals dropped from `3.36M` to `2.33M` tokens (`−30.7%`, `$3.25 → $2.69`, `10/14 → 13/14`).
- **Platform and environment (separate from harness):** most of a session's startup window comes from the host platform, interactive/desktop surfaces, synced account skills and MCP schemas. Scoping MCP servers to the projects that need them and enabling deferred loading (`alwaysLoad: false`) reduces startup context further without changing the harness.

**Known limitations:**
- **Task Gate:** heuristic reminder only (see limitations above). The harness installs the hook for Claude Code only. Codex and Antigravity support Stop hooks natively, but in closing-gate runs they ran `release-readiness` from the instruction alone (8/8), so no adapter is installed there; see [docs/EVIDENCE.md](docs/EVIDENCE.md).
- **Evals:** 2 runs per scenario on short isolated fixtures; single-run formatting or reasoning variance can occur, and automated eval scripts target Claude Code (`claude -p`), while Codex and Antigravity are verified with installer checks and the runtime runs above.

## Development

```sh
python -m unittest discover -s tests -p "test_*.py" -v
python scripts/check.py
```

CI runs installer checks on Windows, macOS and Linux. Local validation does not
replace a Claude Code session check in the recipient's environment.

## Sources and licensing

Original harness code is MIT licensed. Adapted skills retain their upstream MIT
or Apache-2.0 notices. See [ATTRIBUTION.md](ATTRIBUTION.md), [LICENSE](LICENSE) and
[LICENSES/](LICENSES). No third-party plugin is vendored or installed by the file installer; Ponytail is a separately installed plugin.

Installation paths and discovery follow the official
[skills](https://code.claude.com/docs/en/skills) and
[memory](https://code.claude.com/docs/en/memory) documentation.
