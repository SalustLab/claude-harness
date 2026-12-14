# Engineering tasks

Select the section that matches the requested deliverable. Combine
sections only when the user requests more than one outcome.

## Implementation

Specify the externally visible change, the behavior that must survive
and the authorized edit boundary. Leave internals open unless constrained.
Ask for the narrowest check that would fail before the change and pass
afterward. Add a negative case when a wrong implementation could otherwise
pass. For a migration or a state change, preserve the actual rollback and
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

## Debugging

Preserve the exact symptom and known-good comparison. Ask for the smallest
permitted observation that distinguishes competing causes. Compare the
same input and environment where possible. If the baseline also fails,
revisit the attribution before chasing a change-specific explanation.
For diagnosis alone, stop at a supported cause or the next discriminating
check. For an authorized fix, require a regression check on the original
failure and confirm that nearby behavior still works.

## Reverse engineering

Identify the artifact and revision, the question and the permitted evidence.
Keep originals intact. Distinguish static observations from runtime traces
and reports from physical devices. Tie each conclusion to a reproducible
location, trace or comparison. Separate facts, inferences and hypotheses
using the project's notation when available. Do not transfer offsets or
assume equivalent behavior across builds without evidence.

Stop when the question is answered or available evidence runs out.
Identify the missing observation and what it would distinguish. Leave
patching, live execution and device access out of a static investigation.
