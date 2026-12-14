# Changelog

All notable changes to `claude-harness` are documented in this file.

## Unreleased (`modernize/subtractive`)

### Added

- **`prompt-engineer`** creates, diagnoses and adapts prompts for Claude Code,
  Codex, Gemini / Antigravity and other models. It can inspect local context
  without performing the requested task. It preserves evidence limits,
  tentative causes and approvals across sessions. The [20 cases and
  comparison guide](docs/PROMPT-ENGINEER-EVALS.md) separate activation,
  prompt quality and recipient outcomes.

### Removed

- **`caveman`, `using-git-worktrees`, `tdd`, `zoom-out`.** Their durable rules moved into `claude/CLAUDE.md` in a few lines: VCS detection and no Git in SVN, native isolation only on request without forced cleanup, test-first and regression tests with independent expectations and boundary-only doubles, and cross-repository/environment facts taken from configuration. `docs/EVIDENCE.md` holds the `tdd` A/B.
- **Visual companion of `brainstorming`** (Node server, Bash wrappers, browser helpers, its test and CI job). Brainstorming keeps its conversation workflow and uses text sketches, Mermaid or static HTML when a visual helps.
- **`diagnose/scripts/hitl-loop.template.sh`.** The human-in-the-loop step now gives numbered steps and the values to report.
- Upgrades remove all of the above from Claude Code, Codex and Antigravity installs, with a backup; the installer can now retire single files inside a kept skill.

### Changed

- **`agent-doctor`** audits for subtraction: obsolete, conflicting, redundant, inferable or bureaucratic instructions; recognizes current instruction formats and treats legacy ones only as migration candidates; no longer recommends routing documents by default.
- **`skill-creator`** is manual-only; its validation and eval tools are unchanged and still installed, because they also evaluate project skills.
- **`web-design-guidelines`** reviews against the pinned rules snapshot only; it no longer loads rules from a mutable upstream branch.
- **`handoff`** names suggested skills without the Claude-only `Skill` tool.
- **`diff-review`** keeps three correctness-relevant smells instead of twelve.
- **Docs.** Ponytail stays an optional recommended plugin with measured A/B results; Context7's CLI + skill mode is documented as an alternative to its MCP; REA stays pinned at 6.3.0, suggested at local scope. The Task gate stays instruction-based in Codex and Antigravity after closing-gate runs (8/8); the docs no longer attribute the missing hook to those platforms. `--gemini` is documented as Antigravity by default, with `--config-dir ~/.gemini` for Gemini CLI.

### Fixed

- Upstream-modification notices pointed to a non-existent `docs/SKILL-UPDATES.md`.

## `optimize/context-budget` (merged)

### Architectural and breaking changes

- **Removed `coding-skill-router`.** Workflows are now selected natively from each skill's description instead of routing every non-trivial task through a 220-line router skill. Upgrading with `scripts/install.py` removes retired `skills/coding-skill-router` files with a backup.
- **Replaced the prompt-based Stop hook with a command hook (`claude/hooks/task-gate.py`).** The closing Task gate no longer runs an extra model call on every stop; it reads the session transcript (and current-turn subagent transcripts) locally with Python's standard library and asks once when a turn edited files without running `release-readiness`.
- **Manual-only skills (`disable-model-invocation: true`).** `agent-doctor`, `caveman`, `tdd` and `using-git-worktrees` are now invoked explicitly via `/name` (alongside `handoff`), reducing the always-loaded skill listing. The test-first rule is stated directly in `claude/CLAUDE.md`.
- **Slimmed `release-readiness`.** Corporate ticket mode and Release Readiness details moved to `claude/skills/release-readiness/references/corporate-and-release.md` (read only when needed). `release-readiness` now invokes `security-audit` when a change touches a sensitive surface.
- **Review routing.** All diff/PR/commit/revision reviews go through `diff-review`, which runs `security-audit` on sensitive surfaces.

### Added

- **Gemini / Antigravity install mode (`scripts/install.py --user --gemini`).** Installs the 15 native skills into `~/.agents/skills` (shared with Codex) and merges `claude/CLAUDE.md` + `gemini/GEMINI.md` into a managed block in `$GEMINI_CONFIG_DIR/GEMINI.md` (default `~/.gemini/config`), without touching `mcp_config.json`, plugins or hooks.
- **Codex install mode (`scripts/install.py --user --codex`).** Installs 15 native skills into `~/.agents/skills` (excluding Claude-specific `skill-creator`) and merges `claude/CLAUDE.md` + `codex/AGENTS.md` into a managed block in `$CODEX_HOME/AGENTS.md`, without touching `config.toml`, MCPs or hooks.
- **Reproducible context measurement (`scripts/measure-context.ps1`).** Measures startup context across `platform`, `harness`, `user`, `user+plugins`, `full` and `project` scenarios using both `/context` and first-request API token counts.
- **Behavioral outcome evals (`tests/behavior-evals.json`).** 7 end-to-end scenarios grading actual code outcomes (hidden acceptance tests, diff snapshots, plan-only/read-only invariants) in addition to skill activation.
- **Migration guide (`docs/MIGRATION.md`)** and unit tests for the Task Gate (`tests/test_task_gate.py`).

### Fixed

- **Installer hygiene and safety (`scripts/install.py`).** Skips `__pycache__` and `*.pyc` files in payload discovery, removes empty directories left by retired skills, merges the `Stop` hook idempotently into `settings.json` / `settings.local.json`, and validates settings structure before writing.
- **Task Gate accuracy (`claude/hooks/task-gate.py`).** Detects file edits made by subagents in the current turn, survives mid-turn context compaction (`isCompactSummary`), and resolves shell variables and `mktemp` scratch targets to avoid false positives on read-only checks.
- **Eval isolation and grading (`run-evals.ps1`, `tests/*.json`).** Refuses `-WorkRoot` paths that inherit an ancestor `CLAUDE.md`, grades against a setup snapshot, tolerates late background-task notifications, and distinguishes read-only `git tag` listings from tag creation/deletion/mutation.

### Measured impact (harness vs platform)

- **Harness fixed startup overhead:** `4.3k → 3.4k` tokens (`/context` delta over clean platform: `1.3k` `CLAUDE.md` + `2.1k` listing for 11 model-invocable skills; `+3.6k` API).
- **Per-task consumption (Sonnet, 2 runs/eval):**
  - Skill evals (38 runs): `35/38 → 37/38`, `6.11M → 5.22M` tokens (`−14.5%`), `245 → 224` turns, `$7.65 → $6.50` (`−15.0%`).
  - Behavioral evals (14 runs): `10/14 → 13/14` (`14/14` in prior run), `3.36M → 2.33M` tokens (`−30.7%`), `136 → 100` turns, `$3.25 → $2.69` (`−17.2%`).
- **Platform and environment effects (separate from harness):** Claude Code's deferred tool loading and external MCP scoping (`alwaysLoad: false` on Context7, project-scoped MCPs) account for additional startup reductions outside the versioned harness.
