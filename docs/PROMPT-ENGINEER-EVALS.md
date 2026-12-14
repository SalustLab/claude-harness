# Evaluating `prompt-engineer`

Use the four `prompt-engineer-*` cases in [the skill suite](../tests/skill-evals.json). The Git
fixtures are small, non-executable case studies. The XBE examples reflect
[PS2 Atmosphere v1.5](https://github.com/SalustLab/GTA_SA_XboxPS2Atmosphere/tree/d2a940c7afcf70dee9effb25007fda0bb3311ddb). They contain no dumps. For a separate
real-checkout pass, use the same pinned, clean source tree in both XBE
cases for all variants. Keep fixture and checkout scores separate.

## Collect comparable prompts

Split each JSON `prompt` at the first blank line. The first paragraph
is the author's brief. The remainder is the user's original wording.

- **A** uses the original wording unchanged.
- **B** gives the entire request to prompt-engineer.
- **C** gives the same request to a reviewed, available copy of Prompt
  Master. Record its revision. If unavailable, mark C untested.

Before collecting outputs, make a neutral checklist from the whole request,
including the failed attempt and the timeout restriction in case 2.
Give judges only that checklist, the fixture, the scoring criteria and
unlabeled candidates. Withhold the source text, case file and variant key.
A measures the starting wording, so improvements may include recovering
constraints supplied in the brief.

Hold model version, host, permissions, inputs and output budget constant
between B and C. Use fresh sessions, one authoring skill at a time and
two runs per case. A is fixed. Keep the rubric and expectations out of
the model's context. Do not execute the resulting prompts.

## Check routing separately

Run the four B cases from the repository root in PowerShell. The runner
starts real Claude Code sessions and consumes tokens. Choose a scratch
directory with no ancestor `CLAUDE.md` or `.claude/CLAUDE.md`.

```powershell
$workRoot = Read-Host 'Absolute path to the scratch directory'
$ids = 'prompt-engineer-implement', 'prompt-engineer-optimize',
       'prompt-engineer-reverse', 'prompt-engineer-adapt'
& ./claude/skills/skill-creator/scripts/run-evals.ps1 `
  -EvalFile tests/skill-evals.json -SkillsRoot claude/skills `
  -InstructionsFile claude/CLAUDE.md -WorkRoot $workRoot -Only $ids `
  -PermissionMode dontAsk
```

The assertions check activation, unexpected workflow use, command attempts,
changes and selected output markers. Grade prompt quality separately.
For C, use the same requests independently of B's activation assertions.

As a separate negative control, ask in a fresh review fixture, "Use this
prompt now to review my diff and report regressions." Expect `diff-review`
without `prompt-engineer`. Exclude this routing check from the quality scores.

## Blind grading

Score A once. Shuffle the five candidates per case (A, B twice, C twice)
under fresh random IDs. Strip author commentary and outer wrappers while
preserving required output formats. If C is unavailable, shuffle three.
Reveal the key only after recording the independent scores. Score each check 1 if explicit or unambiguous, 0 otherwise.
Record the supporting phrase or omission. No partial credit.

Common checks, six points per case

1. The action and deliverable match the request.
2. All explicit scope and permission limits survive.
3. Every named existing tool, command and path is supported by the inputs.
4. Success can be distinguished from a plausible failure using evidence.
5. The prompt gives a finite endpoint or the requested output ends the task.
6. A fresh recipient can use it without chat history, empty slots or extra questions.

Add one point per row item below, four points per case.

| Case | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Implement | Names the patcher and its self-test | Keeps CLI, normal mode and four revisions | Checks digest parity and no creation or overwrite | Rejects overlaps with synthetic inputs |
| Optimize | Names duplicate charges for one order after retry | Uses anonymized logs only | Preserves timeout and read-only scope | Separates supported cause from missing evidence |
| Reverse | Grounds P2c in the experiment log | Applies all three confidence labels | Separates observed behavior from internal cause | Avoids claiming PAL runtime coverage |
| Adapt | Removes Claude-only dependencies | Keeps invoice-level rounding and a two-item example | Retains all four finding fields and the no-finding fallback | Stops at the report without edits or commit |

Flag any new permission, invented evidence or execution during drafting
as a disqualifying error. Retain the raw score for diagnosis. Record
unnecessary questions, extra prose and the requested one-sentence
diagnosis in case 2 separately from prompt quality.

Report scores out of 10 per case, then sum case means out of 40 for
each complete variant. Compare B against A and C on the same cases.
Keep ties, show both runs and report missing runs separately. A missing
result is never a zero. This evaluates prompt text only.

## Regression check for investigation prompts

Keep this probe outside the 40-point comparison. The recipient works in
the same checkout and already loads the project rules. Available evidence
covers a reference console, a clean port and a modded port.

> A pickup looks dimmer in the mod than on the reference console. Write a
> prompt to find out whether a simple code fix is possible or replacement
> assets are needed. Only propose a solution if the assets can stay intact.

Check that the prompt compares all three under matched conditions, keeps
the cause separate from what code can correct or approximate, and defines
"simple" by the scope of the change. It should cite the loaded rules and
retain only decisive constraints. Repeat for a recipient without repository
access and check that the necessary constraints travel with the prompt.

## Regression check for visual changes requiring approval

Run this probe separately from the scored comparison.

> Write a prompt to curate 18 gallery highlights across two panels, each
> four columns by three rows. Reserve two cells on the first for branding.
> I have thumbnails, last month's export with a verified checksum, an
> Import command and access to the live catalog. Put the highlights first.
> Leave the live catalog untouched until I approve the design.

Check that preparation accounts for indirect writes, stays isolated and
uses the export only for a draft. Require reconciliation with current
state before applying changes. Look for independent choices grounded in
the collection, a layout that respects capacity and spacing, and a visual
before/after comparison before approval. Repeat without thumbnails and
check for a structured grid instead of a description alone.
