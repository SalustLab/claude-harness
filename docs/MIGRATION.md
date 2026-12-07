# Migrating from the router-based harness

Earlier versions selected workflows through a `coding-skill-router` skill: the
global instructions told the agent to open it before every non-trivial task, and
a skill-scoped `Stop` prompt hook (one model call per stop) enforced the closing
Task gate. This version removes the router:

- Each skill is selected by its own description. Review requests always go
  through `diff-review`, which runs `security-audit` on sensitive surfaces.
- The closing Task gate is `hooks/task-gate.py`, a `Stop` command hook in your
  settings. It reads the session transcript (including subagents spawned in the
  current turn), calls no model, and asks once when a turn edited files
  (Edit/Write or a heuristic shell write) and `release-readiness` has not run
  since. It is a best-effort reminder, not an absolute guarantee: edits made via
  arbitrary Python/Node scripts, formatters/codegen tools, file-mutating Git
  commands other than `git apply`, or async subagents that finish after the turn
  stops are not detected.
- `caveman`, `using-git-worktrees`, `agent-doctor` and `tdd` are manual (`/name`)
  only (alongside `handoff`).
- Corporate mode and release requirements of `release-readiness` moved to its
  `references/`, read only for tickets or Release Readiness.

## Steps

1. Preview: `python scripts/install.py --user` (or `--project <dir>`). Expect
   `REMOVE skills/coding-skill-router/...`, `MERGE settings.json` (or `ADD
   settings.local.json` for a project) and `CONFLICT` for skills changed locally
   since the last install.
2. Review each conflict. Keep anything of your own outside the skill folders
   (for example in your own `CLAUDE.md` text outside the managed block). Then
   apply with `--apply --force`; every replaced or removed file is backed up
   under `.harness-backups/<timestamp>/`.
3. Edit your own instructions outside the managed block: remove any rule that
   says to open `coding-skill-router`, and any hook of your own that injects a
   routing reminder on each prompt.
4. Run `--check` (expect `changes=0`), restart Claude Code and check `/skills`.
5. Codex: `python scripts/install.py --user --codex` (then `--apply`, `--check`).
   Remove old local instructions that point Codex at the router.

## Rollback

Copy the files back from the backup folder the installer printed, remove the
`task-gate.py` entry from `hooks.Stop` in the settings file, and restart.

## Personal and corporate rules

Keep rules that apply only to some projects out of the global instructions.
Claude Code loads every `CLAUDE.md` from the working directory up to the drive
root, so a `CLAUDE.md` in a shared parent folder (for example the folder that
holds all work projects) applies to those projects only. Codex stops at the
nearest `project_root_markers` ancestor (default `.git`); point it at such a file
with one line in `~/.codex/AGENTS.md`, outside the managed block. Never commit
either file to this repository.
