# Installation and adaptation

## Choose scope

Project scope installs into `<project>/.claude`. User scope installs into
`CLAUDE_CONFIG_DIR` when set, otherwise `~/.claude`. The default invocation writes
nothing and requires an explicit target. Preview and apply use the same options.

Review `claude/CLAUDE.md` and `claude/hooks/task-gate.py` first. Adapt rules to the recipient's
actual environment and project requirements. Do not infer tracker names,
deployment flow, database access or permissions from this package.

The installer adds a managed block to the destination's `.claude/CLAUDE.md` (or
user-config `CLAUDE.md`), copies twelve skill directories including licenses
and the `hooks/task-gate.py` Stop hook, and merges one hook entry into
`settings.json` (user scope) or `settings.local.json` (project scope). The entry
uses absolute paths to the installing Python and the hook; rerun the installer
after moving either. Files of the retired `coding-skill-router` are removed with a backup.
It does not replace a project-root `CLAUDE.md` or `AGENTS.md`. Existing root and
nested instructions may both load: inspect their compatibility before applying.

## Preview, apply and check

```sh
python scripts/install.py --project /path/to/existing-project
python scripts/install.py --project /path/to/existing-project --apply
python scripts/install.py --project /path/to/existing-project --check
```

Optional skills (such as `text-humanizer`) are skipped by default. Pass
`--with text-humanizer` (or `--with all`) on preview, `--apply` and `--check`
to include them.

The output reports paths and actions, not file contents or credentials:

- `ADD`: a missing file.
- `APPEND`: add the managed instruction block without changing existing bytes.
- `MERGE`: update the harness `Stop` hook entry inside `settings.json` / `settings.local.json` while preserving other keys.
- `REMOVE`: remove a retired harness file that still holds bytes the harness shipped (backed up first); a changed retired file is a `CONFLICT`, and files the harness never shipped are left alone.
- `CONFLICT`: an existing skill file or managed instruction block differs.
- `SAME`: already installed; counted in the summary.

`--check` is read-only: exit 0 means the installed payload matches, exit 1 means
differences or an error. A preview with unresolved conflicts also exits 1. Nothing
is applied until every conflict has been resolved or its replacement authorized.

No existing skill file is silently overwritten. Inspect conflicts locally, merge
intentional customizations yourself, or authorize `--force` for replacements:

```sh
python scripts/install.py --project /path/to/project --force
python scripts/install.py --project /path/to/project --force --apply
```

`--force` never removes unrelated files or discards instruction text outside the
managed block. Backups are saved before existing files change, including the
first append to an existing instruction file. A preflight check detects changes
since planning; interrupted writes attempt to restore only this run's own bytes.
Avoid editing target files concurrently with installation.

## Updates and local changes

Pull updates in this checkout, inspect them, then preview against the same target.
Unchanged files are a no-op; changed existing payload files are conflicts until
reviewed. Preserve local rules or reapply customizations from a backup. The
installer does not fetch network content or execute bundled helper scripts.

The backup location is `<config>/.harness-backups/<UTC timestamp>-<id>/`.
It contains the previous bytes at their relative paths and a parent `.gitignore`
keeps backups out of normal Git staging. Backups can contain private local
instructions: do not publish them or bypass their ignore rule.

For recovery, inspect the printed backup and restore only the chosen files to
the same target. Stop the agent first; do not replace a whole profile directory.
To remove the harness, delete only its marked block and the installed skill
directories you have confirmed belong to it. Keep local text, unrelated skills
and any customizations. Recover earlier same-named skills from the backups.

## Runtime verification

Restart Claude Code and run `/skills`. Check the twelve names, then try a small
read-only request to map part of your project. `--check` proves files match; it
does not authenticate Claude Code, prove tool availability or test model behavior.
Where the host provides a different skill-loading tool, adapt the invocation
instead of inventing tool names.

## Codex

`python scripts/install.py --user --codex` (then `--apply`, `--check`) installs the
skills (except the Claude-specific `skill-creator`; Codex has its own) as native
Codex skills in `~/.agents/skills` and writes `claude/CLAUDE.md`
plus `codex/AGENTS.md` as one managed block in `$CODEX_HOME/AGENTS.md`; text outside
the block stays. Files of the retired router in the deprecated `$CODEX_HOME/skills`
are removed with a backup. No hook, MCP or `config.toml` change is made; the
closing gate is an instruction there (Codex supports Stop hooks, but runs showed
the instruction suffices, see [EVIDENCE.md](EVIDENCE.md)). Codex reads
`AGENTS.md` from the nearest `project_root_markers` ancestor (default `.git`) down to
the working directory, so instructions in a parent folder of a non-Git project load
only when that folder holds a configured marker. Restart Codex and check `/skills`.

## Antigravity and Gemini CLI

`python scripts/install.py --user --gemini` (then `--apply`, `--check`) installs the
same eleven skills in `~/.agents/skills` (shared with Codex, without duplicating
skill folders) and writes `claude/CLAUDE.md` plus `gemini/GEMINI.md` as one
managed block in `$GEMINI_CONFIG_DIR/GEMINI.md` (default `~/.gemini/config`, the
Antigravity global rules file); text outside the block stays. No hook, plugin or
`mcp_config.json` change is made. Start a new session to pick up the changes.

Antigravity CLI 1.5.26 was checked: it lists the skills from `~/.agents/skills`
and hides the manual-only ones. Gemini CLI is a different runtime: it reads
`~/.gemini/GEMINI.md` and documents `~/.agents/skills` as a skills alias, so use
`--gemini --config-dir ~/.gemini` for it; that combination was not tested here.

The closing Task gate is an instruction in both. Their native Stop hooks were
not needed in the measured runs; see [EVIDENCE.md](EVIDENCE.md).

## Ponytail plugin

Ponytail ([DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail),
MIT) is a recommended part of the harness, installed as a Claude Code plugin,
not copied into this repo. It keeps a simplicity ladder active (smallest complete
change, named skips) and adds `/ponytail-review`, `/ponytail-audit`,
`/ponytail-debt`, `/ponytail-gain` and `/ponytail-help`. The harness works
without it.

It runs session hooks and, by default, writes a per-project task ledger to
`~/.config/ponytail/band/`. An optional webhook stays empty unless configured.
Review the plugin before installing and get the user's confirmation first; the
file installer above never touches plugins.

Agent steps, once the user confirms (user scope shown; use `--scope project` to
share it with a team):

```sh
claude plugin marketplace add DietrichGebert/ponytail
claude plugin install ponytail@ponytail --scope user
claude plugin list
```

If `claude plugin` is unavailable, use `/plugin marketplace add
DietrichGebert/ponytail` and `/plugin install ponytail@ponytail` inside Claude
Code. If it is already listed, do nothing. Ask the user to restart Claude Code,
then confirm with `/ponytail-help`; report discovery as unverified until then.
Do not enable marketplace auto-update unless the user asks.

## Optional integrations

- Context7 (recommended) can help look up versioned library docs. Official docs
  and installed sources are valid fallbacks; no API key is included or needed for
  installation. Prefer `"alwaysLoad": false` in Claude Code so tool schemas load
  on demand, and keep any API key in an environment variable (e.g.
  `env_http_headers` in Codex `config.toml`), never hardcoded in plain text.
  Context7's official CLI + skill mode (`npx ctx7 setup --cli`) is an
  alternative to the MCP server; use one or the other.
- REA (optional, specialised) can help reverse engineer binaries, apps and bundles when
  source is missing. Use it only on artifacts the user is authorized to analyze,
  and prefer project/local scope (`-s local`) so its tool list is not loaded in
  unrelated projects. Keep the pinned version until a newer one has been
  reviewed and tested. See the README for setup commands for both servers.
- Browser MCPs may help UI tests when the user authorizes them. They are not
  configured by this package.
- `skill-scanner`'s automated scan needs PyYAML (via `uv` or a throwaway virtual
  environment); without it the skill falls back to a manual review.
- `skill-creator`'s validation and eval scripts need PowerShell (Windows
  PowerShell 5.1 or `pwsh`); evals start real `claude -p` sessions and cost tokens.
- `web-design-guidelines` reviews against its versioned rules snapshot and never
  fetches rules at run time; updating the snapshot is a reviewed maintenance step.

Do not weaken permissions, set a paid model, install MCP servers or log in to
services to make the basic harness work. Those are separate choices for the user.
