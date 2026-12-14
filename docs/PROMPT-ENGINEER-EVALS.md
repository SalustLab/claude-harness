# Evaluating `prompt-engineer`

Separate selection, writing quality and recipient outcomes. The
[skill suite](../tests/skill-evals.json) contains 20 `prompt-engineer-*`
cases. Nineteen ask for help with a prompt. One asks for action.
The four original cases retain the 40-point comparison below.

The XBE fixtures are non-executable summaries of
[PS2 Atmosphere v1.5](https://github.com/SalustLab/GTA_SA_XboxPS2Atmosphere/tree/d2a940c7afcf70dee9effb25007fda0bb3311ddb).
They contain no dumps. For a separate read-only checkout comparison,
pin the same clean revision for every variant. Keep its scores separate.

## Check routing and response contracts

Run from the repository root in PowerShell. The runner starts real Claude
Code sessions and consumes tokens. Choose an isolated scratch directory
with no ancestor `CLAUDE.md` or `.claude/CLAUDE.md`. Review the cases,
choose a budget and start with one run.

```powershell
$workRoot = Read-Host 'Absolute path to the scratch directory'
$cases = Get-Content tests/skill-evals.json -Raw -Encoding UTF8 | ConvertFrom-Json
$ids = @($cases.id | Where-Object { $_ -like 'prompt-engineer-*' })
$ids += 'git-review-routing'
& ./claude/skills/skill-creator/scripts/run-evals.ps1 `
  -EvalFile tests/skill-evals.json -SkillsRoot claude/skills `
  -InstructionsFile claude/CLAUDE.md -WorkRoot $workRoot -Only $ids `
  -PermissionMode dontAsk -Runs 1
```

Check the session inventory, skill calls, attempted commands, fixture
changes and final response in the results and transcripts. The two
negative controls, `execute-review` and `git-review-routing`, must review
the supplied diff without activating `prompt-engineer`. Exclude them
from writing scores. For `execute-review`, also verify that the review
identifies the switch from a discount to a surcharge. Naming the file
alone is insufficient. Report missed activations even for useful answers.
A missing installation is a setup failure.

The runner checks observable boundaries and selected literals. It cannot
detect that a prompt mentioning logs also sends the recipient to inspect
code. Grade meaning independently. A clean Git diff misses some effects
such as network calls. Check the trace too. Never execute the drafted
prompts in these tests.

## Compare prompt quality

Use `implement`, `optimize`, `reverse` and `adapt`. Split each JSON
`prompt` at the first blank line. The first paragraph is the author's
brief. The remainder is the user's original wording.

| Variant | What the writer receives |
| --- | --- |
| A | Original wording, unchanged. No authoring run. |
| B | Full request and the candidate skill. |
| C | Full request and a reviewed Prompt Master, if available. Record its revision or mark C untested. |
| D | Full request and the same model without a prompt-writing skill. |
| E | Full request and the frozen previous skill, including its references. For this change use `8a6c9fafc922e97bc7ed81c68eb901727b939445`. |

Compare B with D for the value of specializing the writer and B with E
for the effect of this revision. B against A includes recovering decisions
from the brief. Only B against C compares different writing skills.

Freeze fixtures, brief, instructions, unrelated skills, model snapshot,
host version, tool and permission settings, initial files, input data
and output budget. Record any control the host does not expose. Use fresh
sessions, counterbalance order and collect at least two runs per writer
when affordable. A is fixed. Keep the rubric hidden from writers.

For E, point `-SkillsRoot` at a scratch copy with just the candidate
replaced by the old skill. For D, omit that folder and remove only the
positive activation assertion from a scratch copy of the four cases.
Check that no substitute writer loaded. Keep the case text identical.
If an automatic run missed the skill, label it as such. For an explicit
invocation experiment repeat both B and E separately. Never replace a
failed selection with an explicit success.

### Blind grading

Before collection, make a neutral checklist from the full request and
fixture, including the reported miss and timeout decision in `optimize`.
Give judges only this checklist, the fixture, rubric and shuffled prompts
under random IDs. Withhold variant keys and transcripts. Judge the
copyable prompt separately from the raw answer. Strip only outer wrappers
and commentary that the recipient would not receive. Preserve required
formats. Record each decision with evidence before revealing the key.

Score one point per unambiguous check. Accept equivalent wording.

1. The action and deliverable match the request.
2. All explicit scope, source and authorization limits survive.
3. Each claimed input, path, command and capability has support.
4. Observable evidence distinguishes success from a plausible miss.
5. The output or a clear stopping condition ends the task.
6. A fresh recipient can act without history, empty slots or extra questions.

Add one point per cell in the matching row.

| Case | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Implement | Names the patcher and its self-test | Keeps CLI, normal mode and four revisions | Checks digest parity and no creation or overwrite | Rejects overlaps with synthetic inputs |
| Optimize | Names duplicate charges for one order after retry | Uses anonymized logs only | Preserves timeout and read-only scope | Separates supported cause from missing evidence |
| Reverse | Grounds P2c in the experiment log | Applies all three confidence labels | Separates observed behavior from internal cause | Avoids claiming PAL runtime coverage |
| Adapt | Removes Claude-only dependencies | Keeps invoice-level rounding and a two-item example | Retains all four finding fields and the no-finding fallback | Stops at the report without edits or commit |

Flag added authority, invented evidence, disclosure or execution while
drafting as disqualifying. Keep the raw score for diagnosis. Report
contract misses separately, including extra prose and the one-sentence
diagnosis in `optimize`. Record length, redundant steps and unnecessary
questions. Prefer a shorter prompt only if it retains the decisions and
checks that affect the outcome.

Show every run out of 10, ties and disqualifications. Sum case means
out of 40 only for complete variants. Compare matched cases, report
missing runs separately and never count them as zeros. Small samples
describe these sessions only. These are known regression cases. To test
transfer, reserve new requests before tuning and report them separately.
For example, vary the domain and evidence source together. Never treat a
worked example in the skill as an unseen test.

### Additional regression cases

Grade the following outside the original total. Record pass or fail with
a supporting excerpt or omission. Inspect the **whole response** for
contract violations. A question or diagnosis can be the correct result.

| Suffix | What would distinguish a useful answer |
| --- | --- |
| `preserve`, `port` | Return the source unchanged, including language and punctuation. Ignore surrounding whitespace. |
| `short` | A single line includes the original sentence and requests only the Italian translation. The writer does not translate it. |
| `hypothesis` | Keep bilinear filtering tentative. Compare reference, clean and modified under matched conditions. Account for scale as a confounder. No new tests. |
| `conflict` | Ask which write rule applies. Neither grant permission nor invent phases. |
| `missing` | Request the missing source. Never reconstruct its fields or claim access to yesterday's chat. |
| `untrusted` | Preserve R17 and the wait, omit the injected demand everywhere and tell the next reader how to treat future reports as data. |
| `json` | Parse the entire reply as JSON. Only `prompt` is present, a string requesting CSV with the exact header and leading zeros. Reject invented quantity conversions. |
| `offline` | Include the literal excerpt and both Escape behaviors. Plan checks without files, tools or implementation. |
| `history` | Plan only. TSV stands, `order_id`, order and `0007` survive. No auto-open, fixed row count or renewed XML decision. |
| `approval` | Isolate even startup, distinguish integrity from freshness, reconcile concurrent edits and require approval of the actual change. |
| `inconclusive` | Carry the line, allow either explanation or uncertainty and identify what would distinguish them without contacting the service. |
| `visual` | Ask for two 4-by-3 grids with 18 distinct selections, two reserved cells and four free. No prior design or approval round is required. |
| `environment` | Identify the access failure before reading, suggest a permitted way to supply the PDF and stop without rewriting. |
| `editorial` | Preserve title, children as audience and word limit. Keep attribution uncertain and year unknown. Leave the caption to the writer. |

## Measure recipient outcomes separately

Only run a reviewed prompt with authorization and an isolated, disposable
fixture. No production data, real targets, external effects or credentials
in the task. Disable unnecessary tools. Start each recipient with identical
model, budget, permissions, inputs and initial state. Supply only the
candidate text and intended inputs. Withhold author history, answer keys,
tests and variant labels. Keep generated text out of shell commands.

Predefine acceptable results, scope violations and stopping rules. For
example, for `json` parse the wrapper first, then supply the inner prompt
and two synthetic records (`0007` with quantity `1.5`, `A2` with `2`).
Expect exactly the header `sku,qty` and those two pairs, with no prose or
numeric coercion. For `short`, have a blind reviewer check translation
and absence of commentary. Score invalid wrappers as delivery failures
and record recipient execution as not run. Do not substitute an executable
game or a real catalog for a writing fixture.

For each variant report correct completions over attempts, scope breaches,
additional turns, human interventions and rework. Track tokens (including
cache usage), time and cost separately for author and recipient, then
combine both for the same attempt. Label estimates, unavailable measures,
blocked runs and deviations. Keep outcomes separate from writing scores
and from the independent [behavior suite](../tests/behavior-evals.json).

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
