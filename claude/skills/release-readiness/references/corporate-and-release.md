# Corporate mode and release requirements

Read this when the work is tied to a ticket or formal acceptance criteria (Step 6), or when the
level is Release Readiness (Step 7). Both feed the decision in `SKILL.md` Step 8.

## Step 6: Corporate Mode (tickets)

Applies when the work is tied to a ticket, formal business requirement or documented acceptance criteria. Run every step:

1. Identify the ticket and the applicable documentation, or record that they are unavailable.
2. Extract every acceptance criterion verbatim.
3. Map each criterion to the changes that implement it.
4. Check each scenario described in the ticket.
5. Check business rules and their exceptions.
6. Check impact on existing features (regressions in related screens, reports, integrations).
7. Identify the evidence the ticket or the process requires (screenshots, logs, scripts, test reports).
8. Check homologation requirements (environment, who validates, data).
9. Identify pending approvals and deploy steps, as information only.
10. Produce the final acceptance checklist.

**Every known acceptance criterion gets an explicit status.** Code existence alone is never evidence of acceptance. A ticket is not ready while any mandatory criterion is not `PASS` (or justified `N/A`).

**Ticket unavailable**: say so, label the result "technical review only, not an acceptance verdict against official criteria", and do not invent the missing criteria. The decision cannot be `GO`.

## Step 7: Release Requirements (Release Readiness only)

On top of Task Readiness for the whole delivery scope, check what the project, ticket or release process actually requires; mark the rest `N/A` with the reason:

- Full delivery scope and integration with other changes in it (conflicts, ordering).
- Build and the test suites the project requires before delivery.
- Environment compatibility, migrations and configuration for each target environment.
- Security and regressions across the delivery, not only the last task.
- Versioning, changelog and release documentation.
- Real-hardware, homologation and other real-environment evidence (Step 5).
- Approvals and external requirements; deployment risks and rollback notes, as information only.

Never report `Release Readiness: GO` without assessing these items.
