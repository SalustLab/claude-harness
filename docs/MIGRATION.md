# Migrating to the current harness

## From the previous release (retired skills)

This release removes components whose job modern agents already do, or whose
rules now live in the always-loaded instructions:

| Retired | What replaces it |
|---|---|
| `caveman` | The host's own style and effort settings, and your preferences |
| `using-git-worktrees` | Instructions: detect the VCS, no Git in SVN, isolation only on request with native tools, no forced cleanup |
| `tdd` (and `references/test-quality.md`) | Instructions: test first when specified, regression test per bug fix, public-interface tests, independent expectations, boundary-only doubles |
| `zoom-out` | Native exploration; the cross-repository/environment rule stays in the instructions |
| `brainstorming` visual companion (`visual-companion.md`, `scripts/`) | Text sketches, Mermaid or static HTML on request; the conversation workflow is unchanged |
| `diagnose/scripts/hitl-loop.template.sh` | Numbered manual steps with values to report |

Preview first. Expect `REMOVE` for retired files that still hold bytes this
harness shipped, `CONFLICT` for retired files you changed, and `CONFLICT` for
every kept skill file that changed since your last install. Files the harness
never shipped (your own skills with the same names, extra files in a retired
folder) are left alone. Review the conflicts, keep what you need outside the
managed block, then apply with `--apply --force`: every replaced or removed
file is backed up under `.harness-backups/<timestamp>/`. Finish with `--check`
(expect `changes=0`) and restart.
For Codex and Gemini / Antigravity, rerun with `--codex` / `--gemini`: the
retired skills are removed from `~/.agents/skills` the same way.

## From the router-based harness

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
- `agent-doctor`, `skill-creator` and `handoff` are manual (`/name`) only.
- Corporate mode and release requirements of `release-readiness` moved to its
  `references/`, read only for tickets or Release Readiness.

### Steps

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

### Rollback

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

## Measured impact and residual limitations

- **Harness gains (router removal release):** fixed startup overhead fell from `4.3k` to `3.4k` tokens
  (`/context` delta over clean platform: `1.3k` `CLAUDE.md` + `2.1k` for 11
  model-invocable skills; `+3.6k` API), the 220-line router is no longer loaded
  per task, and isolated evals dropped `−14.5%` to `−30.7%` in cumulative tokens
  and `−15%` to `−17%` in cost while improving pass rates (`35/38 → 37/38` skill
  evals, `10/14 → 13/14` behavioral evals).
- **Platform and environment gains (separate from harness):** deferred tool
  loading in Claude Code and scoping external MCPs (`alwaysLoad: false` on
  Context7, local scope for project-specific MCPs) account for additional
  startup reductions outside the repository.
- **Residual limitations:** `task-gate.py` is a heuristic reminder (see above);
  eval suites run 2 trials per scenario on short isolated fixtures (so
  single-run variance can occur) and automate Claude Code only (Codex is
  verified with installer checks and runtime smoke sessions).
