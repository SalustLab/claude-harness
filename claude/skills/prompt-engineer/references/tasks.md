# Task patterns

Use only the distinctions that affect the requested outcome. For work
in stages, say which result or approval permits the next action.

## Implementation

Specify the externally visible change, the behavior that must survive
and the authorized edit boundary. Leave internals open unless constrained.
Ask for a check that exposes the missing behavior before the change and
passes afterward. Verify preserved behavior against the same baseline.
Add a negative case when a wrong implementation could otherwise pass.
For a migration or a state change, preserve the actual rollback and
approval requirements. Stop after reporting the change and verification
unless a further action was requested and authorized.

> A repeated import with the same key must leave one record.
> A different key must still create a record. Demonstrate both through
> the existing import interface and report any untested paths.

## Audit or review

Define the scope, comparison point and failure of interest. Keep the
review read-only. For each finding ask for location, evidence, impact
and the condition that triggers it. Separate unresolved risks from
confirmed defects. Allow no findings, with coverage and gaps. Stop at
the report. A recommendation conveys no permission to apply it.

## Planning

Name the decision the plan must support. Keep accepted choices fixed.
Request dependencies, sequencing and a way to check the outcome of each
meaningful stage. For an open trade-off, ask for a recommendation tied to
the user's constraints. Include rollback only where relevant. Finish with
a usable plan and unresolved decisions. Do not start implementation.

## Changes with external effects

Protect the live target from the first call. Initialization, imports
and even reads can write metadata, trigger sync or send notifications.
Check before using them. Until the required approval, prepare in memory
or on an isolated copy without live effects. If unsure, stop before the
call. Approval of a preview covers only the agreed action and scope.

A matching checksum establishes integrity against a trusted digest.
A snapshot may still be stale. Use it for a draft, then reconcile with
current state. If others can write, guard the actual change against a
newer revision. If that fails, preserve their work and reconcile again.
Obtain fresh approval if the approved change would differ. If a safe
comparison or write is impossible, stop at the draft.

## Visual and creative work

Give the audience, intended effect and fixed constraints. Leave open
choices to the recipient. For curation, honor preferences and ground
selection in available signals such as usage, themes or contrast.

For spatial work, show the composition at the actual dimensions.
Check capacity, reserved areas and spacing. For approval of a redesign,
compare current and proposed layouts before applying changes. Use real
assets if available, otherwise labeled maps showing occupied, reserved
and empty space. A new design may need only the proposal.

## Feasibility

Separate cause from what each allowed approach can change. A data
difference might be fully correctable in code. A data edit might only
mask a defect. Evaluate alternatives against the same constraints and
distinguish a full fix from an approximation. Recommend a strategy only
when requested and its conditions are met.

## Investigations

Keep the exact symptom and known baseline. Ask for the smallest
permitted comparison that separates plausible explanations. Match
inputs and conditions, varying one relevant factor when possible.
For example, compare a reference with a clean port for pre-existing
differences, then clean with modified for regressions. If both the
input size and algorithm changed, timing alone cannot isolate either.

Stop at a supported answer or when permitted evidence runs out. State
what remains uncertain and what missing observation would distinguish
the alternatives. For an authorized fix, check the original failure
and nearby behavior.

### Reverse engineering

Identify the artifact and revision, the question and the permitted evidence.
Keep originals intact. Distinguish static observations from runtime traces
and reports from physical devices. Tie each conclusion to a reproducible
location, trace or comparison. Separate facts, inferences and hypotheses
using the project's notation when available. Do not transfer offsets or
assume equivalent behavior across builds without evidence.

Leave patching, execution and device access out of static analysis.
