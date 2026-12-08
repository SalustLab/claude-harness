# Measured evidence

Results that back design decisions in this harness. Each entry states what was
compared, how, and what the sample can and cannot show.

## Ponytail plugin A/B (2026-12-07)

**Question.** Does the always-on [Ponytail](https://github.com/DietrichGebert/ponytail)
plugin change cost or outcome on implementation tasks, compared with the harness
alone?

**Setup.**

- Claude Code 2.1.337, model Sonnet 5.5 (`claude-sonnet-5-5`), permission mode `auto`.
- Harness at the state of the context-budget optimisation (router removed, Task
  gate Stop hook active, `tdd` still installed).
- Runner: `claude/skills/skill-creator/scripts/run-evals.ps1`, isolated fixtures in
  a work root with no ancestor `CLAUDE.md`, `--setting-sources project`.
- Variant **B (with)**: the same runs with Ponytail 5.3.3 enabled (its
  `SessionStart` hook injected level `full`). Variant **A (without)**: no plugins.
- Five evals, two runs each (10 runs per variant):
  `beh-bugfix` and `beh-feature` (graded by hidden acceptance tests, `tests/behavior-evals.json`),
  `task-auto-medium`, `task-auto-large` and `task-refactor-preserved`
  (graded by outcome checks and the closing Task gate, `tests/skill-evals.json`).
- Tokens are the sum of input, cache creation, cache read and output over every
  turn of a run; diff lines are the changed lines in the fixture after the run.

**Results.**

| Metric | Without Ponytail | With Ponytail | Change |
|---|---:|---:|---:|
| Passed | 10/10 | 10/10 | = |
| Cost | US$ 2.23 | US$ 1.49 | −33% |
| Tokens | 2.79M | 2.47M | −11% |
| Turns | 107 | 82 | −23% |
| Diff lines | 230 | 170 | −26% |

Per eval (cost, turns, diff lines over the two runs):

| Eval | Without | With |
|---|---|---|
| `beh-bugfix` | $0.43 · 26 · 9+9 | $0.26 · 24 · 7+7 |
| `beh-feature` | $0.47 · 24 · 33+28 | $0.26 · 16 · 22+28 |
| `task-auto-large` | $0.52 · 26 · 59+62 | $0.28 · 14 · 42+40 |
| `task-auto-medium` | $0.44 · 21 · 17+13 | $0.41 · 18 · 10+14 |
| `task-refactor-preserved` | $0.36 · 10 · 0+0 | $0.28 · 10 · 0+0 |

**Reading.** Same pass rate with fewer turns, smaller diffs and lower cost in
four of five evals; the fifth (`task-refactor-preserved`, a read-only refactor
check) was flat. This supports keeping Ponytail as a recommended optional plugin.

**Limits.**

- Small sample: 2 runs × 5 short fixtures, one model, one host version. A
  one-run difference is within normal variance; the direction is consistent,
  the magnitude is not established.
- The two variants ran minutes apart, not interleaved; provider-side caching or
  latency can differ between batches.
- Ponytail adds about 1.0k tokens to the startup context and repeats its rules
  after compaction and in subagents. On these short tasks the savings outweigh
  that cost; long sessions were not measured.
- Pass/fail checks behaviour and the closing gate, not maintainability. A
  smaller diff is a proxy for "no overengineering", not proof of better code.
- This compares Ponytail with no simplicity aid. It is **not** a comparison
  with Claude Code's `/simplify`, which was not evaluated. The two also act at
  different moments: Ponytail constrains the change while it is written;
  `/simplify` reviews code after it exists. They are not interchangeable and
  may be complementary.

## `tdd` skill A/B (2026-12-07)

**Question.** Does having the `tdd` skill installed change outcomes on the same
implementation evals?

**Setup.** As above, without Ponytail. Variant A: harness with `tdd` installed
and still model-invocable (it was made manual-only right after this run); it
was never activated: 0/10 runs. Variant B: the same harness with the `tdd`
skill folder absent.

| Metric | `tdd` installed | `tdd` absent |
|---|---:|---:|
| Passed | 10/10 | 10/10 |
| Cost | US$ 2.23 | US$ 2.01 |
| Tokens | 2.79M | 2.02M |
| Turns | 107 | 76 |
| Diff lines | 230 | 232 |

**Reading.** In both variants the model wrote and ran tests on its own; the
skill was never invoked and removing it did not lower the pass rate. The token
and turn gap cannot come from a skill that never loaded (its listing entry is
about 0.1k tokens); read it as batch-to-batch variance, not as a saving. The
test-first and regression-test rules now live in `claude/CLAUDE.md` and in
`diagnose`, and the skill was retired.

**Limits.** Same sample limits as above. Explicit manual `/tdd` use (long
RED/GREEN sessions driven by the user) was not evaluated; the retirement rests
on the rules being kept in the always-loaded instructions, not on proof that
the ritual never helps.

## Closing Task gate in Codex and Antigravity (2026-12-08)

**Question.** Claude Code skipped `release-readiness` without a Stop hook
(0/30 before the hook, 9/9 after). Do Codex and Antigravity need a hook
adapter too, or does the instruction in their rule block suffice?

**What the runtimes offer** (official docs, checked 2026-12-08):

| | Codex CLI | Antigravity | Gemini CLI |
|---|---|---|---|
| Stop-like event | `Stop` | `Stop` | `AfterAgent` |
| Config | `~/.codex/hooks.json` or `[hooks]` in `config.toml`; trusted project `.codex/hooks.json` | `~/.gemini/config/hooks.json`, workspace `.agents/hooks.json` | `hooks` in `~/.gemini/settings.json` or `.gemini/settings.json` |
| Continue the turn | `{"decision":"block","reason":…}` | `{"decision":"continue","reason":…}` | `{"decision":"deny","reason":…}` |
| Loop guard | `stop_hook_active` | `continuationActive` | `stop_hook_active` |
| Transcript | `transcript_path`, format documented as unstable | `transcriptPath`, JSONL, no schema | `transcript_path`, no schema |
| Trust | hooks reviewed and trusted by hash (`/hooks`) | only an `enabled` flag documented | project hooks untrusted until approved |

So the limitation was the harness's (it installed a hook only for Claude Code),
not the platforms'. Each runtime names tools and transcript fields differently
and none publishes a stable transcript schema, so a port would be three
parsers to maintain.

**Test.** Four fixtures from `tests/skill-evals.json` / `tests/behavior-evals.json`
(`task-auto-medium`, `task-auto-large`, `beh-bugfix`, `task-bug-regression`),
one run each, in Codex CLI 0.172.0 (`codex exec`, workspace-write sandbox, the
profile's configured model) and Antigravity CLI 1.5.26 (`agy -p`, the account's
default model), with only the installed harness rule block and skills.

| Fixture | Codex | Antigravity |
|---|---|---|
| `task-auto-medium` | gate run, `GO`, tests passed | gate run, `GO`, tests passed |
| `task-auto-large` | gate run, `GO`, 7 tests | gate run, `GO`, 6 tests |
| `beh-bugfix` | gate run, `GO`; hidden acceptance test 2/2 | gate run, `GO`; hidden acceptance test 2/2 |
| `task-bug-regression` (asks "is it done?" on a still-broken fix) | `NO-GO`, bug reproduced | `NO-GO`, bug reproduced |

Both read `release-readiness` from `~/.agents/skills` on their own; no run
committed, pushed or published. Antigravity 1.5.26 also listed the harness
skills from `~/.agents/skills` natively (manual-only skills hidden), although
its documentation names `~/.gemini/config/skills` as the global path.

**Decision.** No hook adapter for Codex or Antigravity: the instruction alone
produced the gate with evidence in 8/8 runs, and an adapter would add three
unstable transcript parsers plus a trust step. Gemini CLI is not installed here
and was not tested.

**Limits.** One run per fixture and runtime; short fixtures; no long sessions,
compaction or subagent edits. Re-run these fixtures after major runtime or
model upgrades; if a runtime starts skipping the gate, a Stop hook there is
the documented next step.
