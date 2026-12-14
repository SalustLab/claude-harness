# Engineering tasks

Use the requested deliverable to set the stopping point.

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

## Preparation before approval

If writes require approval, protect the live target from the first call.
Before initialization, import or a read, check for side effects such as
creating files, updating metadata or triggering a sync. Until explicit
approval, prepare in memory or on an isolated copy with no live effects.
If isolation is uncertain, stop before the call and explain the risk.

## Backups and snapshots

A matching checksum verifies integrity against a known digest. Freshness
requires comparison with the live state. Use older snapshots only for
preliminary planning. Before a final or irreversible change, capture the
current state or reconcile the snapshot with it. If that is impossible,
stop at the draft. If differences affect an approved plan, show the
revision and get approval again before applying it.

## Visual layout and curation

Let the recipient choose groupings and highlights without asking the user
to rank each item. Honor known preferences. Otherwise use observable
criteria such as usage data, thematic fit or visual contrast. Compose
within the actual grid, reserved space and capacity, balancing density
and whitespace.

Require a visual comparison of the current and proposed layouts before
approval. Render both with the real assets when available. Otherwise
show labeled grids or maps with occupied, reserved and empty positions
so the user can judge the composition and verify that everything fits.

## Fix feasibility

Separate the cause, the feasible remedies and the recommended strategy.
An asset difference may be correctable in code at runtime. A data change
may also work around a code defect. Assess each allowed route on its
evidence, distinguishing a full fix from a partial workaround. Propose
a strategy only if requested and its conditions are met.

## Debugging and reverse engineering

Preserve the known baseline. When a reference, a clean baseline and a
modified version exist, require all three under matched conditions.
Compare the same input on the reference and clean version to identify
pre-existing differences, then on clean and modified versions to isolate
regressions. If evidence is missing, name the comparison needed and
leave attribution open.

### Debugging

Preserve the exact symptom. Ask for the smallest permitted observation
that distinguishes competing causes. For diagnosis alone, stop at a
supported cause or the next discriminating check. For an authorized
fix, verify the original failure is gone and nearby behavior still works.

### Reverse engineering

Identify the artifact and revision, the question and the permitted evidence.
Keep originals intact. Distinguish static observations from runtime traces
and reports from physical devices. Tie each conclusion to a reproducible
location, trace or comparison. Separate facts, inferences and hypotheses
using the project's notation when available. Do not transfer offsets or
assume equivalent behavior across builds without evidence.

Stop when the question is answered or available evidence runs out.
Identify the missing observation and what it would distinguish. Leave
patching, live execution and device access out of a static investigation.
