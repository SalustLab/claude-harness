---
name: coding-skill-router
description: Select workflows for non-trivial code changes, debugging, architecture reviews, change reviews, security-sensitive work, delivery readiness, agent instructions and skill maintenance. Route by scope and intent rather than task names. Skip for mechanical edits and unrelated questions.
license: MIT
hooks:
  Stop:
    - hooks:
        - type: prompt
          once: true
          prompt: >-
            Closing-gate check for a routed coding session. Input: $ARGUMENTS.
            Return {"ok": true} when stop_hook_active is true, when the last assistant
            message already contains a TASK READINESS report or says release-readiness ran,
            when the work was a narrow fix with no new behavior, or when the session only
            planned or answered without editing code. Otherwise return {"ok": false,
            "reason": "Closing Task gate pending: invoke the release-readiness skill at the
            Task level for this implementation before the final report (coding-skill-router
            gates)."}
---

# Coding Skill Router

Inspect the request, relevant project instructions and existing implementation.
Choose the workflows that help with the actual task. Explain the choice briefly,
open the selected skills, apply them, and report what they found. Announcing a
skill is not evidence that it ran. Invoke skills through the host's skill tool;
read an installed `SKILL.md` directly only when no skill tool exists, because a
direct read skips the skill's hooks. Do not invent tools or capabilities.

## Scope and intent

| Work | Workflow | Conditions |
|---|---|---|
| Mechanical or familiar local edit | Direct edit and relevant check | No mandatory skill package. |
| Unfamiliar or cross-layer behavior | `zoom-out` + `tdd` | Map callers and flow, then test meaningful behavior at public seams. Context7 when framework/library behavior matters. |
| Localized testable behavior or known-cause bug | `tdd` | Establish expected behavior independently of the implementation. Context7 if library behavior is uncertain. |
| Unknown-cause, intermittent or performance bug | `diagnose` | Reproduce and minimise first; confirmed cause hands off to `tdd` at a correct seam. Context7 when the cause may lie in framework/library behavior. |
| Open product/design decision | `brainstorming` | Only when material choices remain unresolved after inspection. Context7 if a framework constrains the design. |
| Domain decision or glossary/ADR work | `grill-with-docs` | Check settled requirements without forcing an interview or creating docs. |
| Structural architecture review | `zoom-out` + `improve-codebase-architecture` | Use only when requested or genuinely needed; ordinary refactors use behavior protection. |
| Refactor | `zoom-out` + `tdd` where useful | Preserve observable behavior; do not write tests that merely repeat the implementation. Context7 if framework constraints matter. |
| Question or decision about a library, framework, SDK, API, CLI or server behavior | Context7 + local inspection | Local code shows how this project uses it; Context7 gives external, version-specific semantics. |
| Agent instructions or skill maintenance | `zoom-out` + `grill-with-docs` as a consistency check | Validate metadata/references for skills; no TDD unless executable behavior changes. |
| Agent-readiness audit | `agent-doctor` | Documentation/navigation gaps, not application runtime bugs. |
| Review of a diff, commit, branch or revision | `diff-review` | Add `security-audit` for a sensitive surface and `web-design-guidelines` when UI review is requested. |
| Security-sensitive change or security request | `security-audit` | Selected by the affected surface, not by size (see gates below). |
| UI/UX or accessibility review | `web-design-guidelines` | Static review; visual checks need authorized browser tools. |
| External skill import or upstream skill update | `skill-scanner`, then `skill-creator` | Scan before copying anything into a skills folder; never run the target's scripts. |
| Skill creation, tuning or evaluation | `skill-creator` | Register new skills in this router; never add a second router. |
| Explicit request for an isolated Git worktree | `using-git-worktrees` | Git only; never automatic and never a prerequisite. |
| User types `/handoff` to pass the session to another agent | `handoff` | Manual only (`disable-model-invocation`); never selected automatically. |
| "Is it done?" or "is it ready to deliver?" | `release-readiness` | Task level for completion; Release level for merge, homologation or publication. |

Select multiple skills when the task spans concerns, but do not load every skill
by default. Use the project's actual scope and risk to scale exploration and
validation. A task's title or tracker does not select a workflow or grant access.

Detect the version control system before VCS-specific steps (`git rev-parse
--show-toplevel`, `svn info --show-item wc-root`; the innermost root wins). Never
run Git commands in an SVN working copy. Skills marked `metadata.vcs: git` are
not selected for SVN or folders without Git.

## Review, security and delivery gates

- **Depth by risk.** Do not stack every skill on every task. Small, low-risk
  changes get the finish checks below only.
- **Security by surface.** Authentication, sessions, permissions, tenant
  filtering, input reaching SQL/shell/HTML/file paths/URLs/redirects, uploads,
  parsing of external data, secrets, crypto, personal-data logging, new
  dependencies, CI changes and external integrations get `security-audit` on that
  scope, even for a one-line change.
- **Review.** `diff-review` on request, for PRs/branches/revisions, or for complex
  diffs before delivery.
- **Task completion.** Close relevant implementations with `release-readiness`
  at the Task level, once, after the last change. The user's request and
  recorded decisions are the specification when no ticket exists. Fix in-scope
  gaps, re-check what the fixes affected and report the rest.
  - Mechanical edits: never. Small local changes: only on request or relevant
    risk. Medium: a short
    checklist when the change is functionally verifiable. Large: always; the
    full matrix for large, ticket-bound or high-risk work.
  - `bug`: the original symptom is gone and regressions were checked.
    `refactor`: behavior preserved and the refactor's goals met.
    `architecture`: the structural goals, with the applicable evidence.
  - Docs-only and skill work use their own validations instead.
- **Delivery.** The Release level runs on request. A Task `GO` never implies a
  Release `GO`.
- **No repeats, no loops.** Cite valid evidence instead of re-running it, even when
  a re-run is cheap. Evidence stays valid for the same scope until a later
  change invalidates it. Calls go one way: router -> `release-readiness` ->
  `diff-review` -> `security-audit`, plus `web-design-guidelines`; none of them
  calls back into the router or `release-readiness`. Fixes after a review or an
  on-demand readiness report are a new routed task; only the closing Task gate
  hands in-scope gaps back to the ongoing implementation.
- **Decisions authorize nothing external.** A `GO`, a clean review or an approved
  audit never authorizes commit, push, merge, publish, deploy, ticket updates or
  messages.

## Design and questions

Settled requirements with one sensible implementation, clear bug fixes and
mechanical changes do not need another design conversation. A directive verb
alone does not resolve an open product choice. Honor an explicit request to skip
design discussion and state material assumptions.

After brainstorming approval or explicit opt-out, return here for execution
skills without selecting brainstorming again for the same settled scope. An
authorized throwaway spike answers a specific uncertainty; retaining it as the
finished product needs its own agreed scope.

Use the project's existing glossary and context layout. Prefer `GLOSSARY.md` /
`GLOSSARY-MAP.md` for new domain glossaries; do not rename or migrate an existing
`CONTEXT.md` convention automatically. Ask only about consequential choices the
request and repository cannot answer. Reuse scoped decisions and authorizations.

## Ponytail gate

Ponytail is a recommended plugin of this harness (install steps: `docs/INSTALL.md`, "Ponytail plugin"). Apply this gate only when it is installed; otherwise skip silently and do not install it unprompted. Base `ponytail` is then persistent via its plugin hook, so the simplicity ladder already covers every diff. It never counts as an execution skill. The router adds:

- After the first plan draft or first diff, check the objective triggers: **3+ new files, any new dependency, a new wrapper/adapter/generic abstraction, ~40+ lines of repeated boilerplate, custom code where stdlib/native/framework/existing project code already solves it.** Any hit → cut before proceeding and say what was cut.
- On-demand variants (user-invoked, not auto-routed): `ponytail-review` (diff bloat review), `ponytail-audit` (whole-repo scan), `ponytail-debt` (shortcut ledger).
- Ponytail never skips or weakens: explicit requirements, tests, validation, migrations, security, accessibility, data integrity, audit/history behavior, database safety, build/lint/test validation.

## Tools and references

### Library documentation (Context7)

Inspect installed versions and local conventions first. Local code is the source
of truth for how this project uses a framework; current documentation is the
source of truth for external, version-specific semantics.

When Context7 is available, it is **required** for deciding, changing or relying
on external framework/library/server semantics, in any language, framework or
platform. Examples: ORM migrations, relationship or delete behavior and generated
SQL, web frameworks, application servers and reverse proxies, HTTP headers,
buffering, streaming and caching, routing and middleware, redirects, cookies,
sessions and authentication, serialization, dependency injection, UI, state, form
and query libraries, build tools and bundlers, export/import and document
packages, test and mocking libraries, cloud SDKs, external APIs and CLIs. Prefer
it over general web search for programming-library questions.

- Skip it only when following an existing local pattern without changing
  external semantics, and say so: `Context7 skipped: followed existing local
  pattern only; no external framework/library semantics changed.`
- Announce `required`, `skipped: <reason>` or `unavailable: <reason>`, never
  "Context7 if needed". Announced means called: do not cancel it afterwards as
  "established knowledge".
- Log `Context7 used: <one-line finding>` on success.
- When it is not installed or fails, log `Context7 unavailable: <reason>`, then
  use official documentation or installed packages and local sources with
  explicit assumptions. Its absence never blocks the task and is no reason to
  ask the user for scope. Never claim a lookup occurred when it did not.

### Other tools

When behavior must be understood from a compiled binary, app package, managed
assembly or minified bundle without usable source, use a reverse-engineering MCP
such as REA if available, only on artifacts the user is authorized to analyze.
Pair it with `zoom-out` or `diagnose`, and cite its evidence.

No external documentation tool is needed for changes confined to local
instructions and established patterns without new external-semantic claims.
Announced tools must be called or their unavailability reported.

Use browser automation and subagents only when available and authorized for the
task. Otherwise perform the relevant review directly or report the limitation.
Accepting a local visual companion does not authorize unrelated remote mutations.
No specific agent model or plugin is assumed.

## Evidence proportional to the work

- `zoom-out`: affected modules/docs, callers and data flow; cross-repo context
  only when needed.
- `grill-with-docs`: requirements checked and contradictions or unresolved
  decisions. Say when no interview or new glossary/ADR is needed.
- `tdd`: public seams, what they cover/miss, and an independent expected result.
  Record RED/GREEN only after actually running the test.
- `diagnose`: a symptom-specific repro command and redacted output, minimised
  scenario and confirmed cause as they become available. A plan is not a run.
- `brainstorming`: agreed design, applicable approval, opt-out or spike scope.
- Architecture review: chosen scope, observed friction and grounded candidates.
- Context7: `used: <finding>`, `skipped: <reason>` or `unavailable: <reason>`
  before the decision that depends on it.
- `diff-review`: VCS and scope command, specification source (or none), findings
  per axis.
- `security-audit`: the surface that triggered it, scope, and findings or "no
  high-confidence vulnerabilities".
- `web-design-guidelines`: rules source (live or snapshot), files reviewed, and
  what still needs visual validation.
- `skill-scanner`: target and source/commit, automated scan run or `NOT_RUN` with
  the reason, assessment.
- `skill-creator`: overlap check, validation result, evals run or `NOT_RUN`.
- `using-git-worktrees`: Git confirmed, existing isolation checked, consent for
  location and branch.
- `release-readiness`: level, specification source, requirement counts by status
  and decision.

In plan mode, perform read-only exploration and record the resulting map and
validation strategy. Describe reproduction rather than executing mutations.
Do not claim reproduction, minimisation or confirmed hypotheses before their
prerequisites occurred. Mark unexecuted checks pending. After approval, reuse
actual evidence from the plan and run whatever remains missing.

## Finish and resume

Review the diff for requirement coverage, regression risk, project-rule
compliance, unrelated changes and bug validation when applicable. Re-run the
checks affected by corrections. Functional tests do not establish visual
equivalence; compare actual changed screens/states with references when that
validation is requested and possible.

Report the outcome, files changed, relevant checks and remaining limitations.
Distinguish `PASS`, `FAIL`, `BLOCKED` and `NOT_RUN`; do not turn missing evaluation
into success. Keep detailed evidence in task artifacts instead of duplicating
it in status messages. Redact secrets.

For resumed work, reconcile task notes with actual Git, service and database
state before repeating external effects. Preserve original authorization scope.
Do not create state files or new process layers when existing task context is
sufficient. `caveman` is optional style and never substitutes for a work skill.
