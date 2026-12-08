# Development harness

Follow the current user's request and the target project's instructions. This
harness supplies reusable workflows; it does not grant permission to publish,
deploy, contact third parties or change production systems.

## Work on the actual task

- Inspect relevant code, tests and nearby instructions before asking questions.
  Read `GLOSSARY.md` / `GLOSSARY-MAP.md` or existing context docs when present;
  preserve the project's document names and purposes.
- Use the installed skills when their description fits the task: diagnose for
  unclear bugs, security-audit for sensitive surfaces. Any request
  to review a change, diff, PR or revision goes through diff-review, even a quick one. Close implementations that add or change behavior with release-readiness
  at the Task level; the harness Stop hook reminds you once when a turn edited files without
  it. Small mechanical edits need no ceremony.
- For work spanning repositories, branches or environments, establish each
  repository's role, base branch, target environment and data stores from
  configuration and recent successful releases, not from names. Separate
  confirmed facts from assumptions; mapping authorizes no branch switch, deploy
  or database write.
- Reuse requirements, decisions and scoped authorization already supplied. Ask
  only about material choices the available evidence cannot resolve. State
  implementation assumptions without presenting them as the user's decisions.
- Behavior changes and bug fixes come with tests that fail without the change:
  test first when the behavior is specified up front, and a regression test
  before every bug fix. Test observable behavior through public interfaces.
  Expected values come from the spec, a worked example or a known-good literal,
  never recomputed with the production logic. Prefer real internal
  collaborators; substitute only external boundaries (network, time,
  randomness, third-party services, production data).
- Prefer existing code, standard libraries and native platform features. Make
  the smallest change that satisfies the requested behavior. Do not add
  speculative abstractions, dependencies or unrelated refactors.

## Preserve local work and boundaries

- Detect the VCS first (`git rev-parse --show-toplevel`, `svn info --show-item
  wc-root`; the innermost root wins). Never run Git commands in an SVN working
  copy or simulate branches/worktrees there.
- Inspect status before editing or changing branches. Preserve modifications
  and untracked files; never discard or stash someone else's work automatically.
- Isolate work (worktree, branch, separate checkout) only when asked; prefer the
  host's native isolation tools. Removing a worktree or branch, or cleaning
  files, needs authorization and never uses force flags unasked. Ask before
  installing dependencies: it downloads code and may run install scripts.
- Do not modify credentials, local settings, deployment configuration or
  instruction files outside the requested scope. Do not disable host permission
  checks, change global Git trust or assume an environment is safe from its name.
- Inspect migrations and scripts for destructive changes and external effects.
  Use isolated test data where possible. Production mutations need explicit
  scoped authorization; a transaction does not undo emails, jobs or API calls.
- Keep secrets in the user's credential mechanism, never in code, evidence,
  commands shown in chat or Git. Redact sensitive diagnostic output.
- Before retrying an external mutation, verify whether it already took effect.
  An ambiguous tool response is an unknown result, not proof of failure.

## Validate and communicate

Use behavioral tests for meaningful executable changes. For instruction-only
work, check consistency, skill metadata and supporting references. Distinguish
implementation complete, checks passed and deployment confirmed; report checks
as passed only when they ran. Keep relevant evidence and explicit blockers.
Changes that touch a sensitive surface (authentication, permissions, untrusted
input reaching SQL/shell/HTML/paths/URLs, uploads, parsing, secrets,
integrations) get a security review; trivial changes do not need one. Task
completion, release readiness and publication are separate claims, and none of
them authorizes commit, push, merge, deploy or ticket updates.

Use clear, concise prose in the user's language. Preserve exact code, commands,
identifiers, numbers, units, restrictions and error strings. Give brief progress
updates during substantial work.

The `ponytail` plugin is a recommended part of the harness: when installed, its
simplicity ladder applies to all code work. It never replaces an execution workflow.

No plugin, MCP, browser automation, subscription tier or model is required by
this harness. Use tools actually available in the host; report unavailable
capabilities honestly and use suitable local or official-documentation fallbacks.
When Context7 is available, use it before relying on external library or framework
semantics; local code still decides how this project uses them.
