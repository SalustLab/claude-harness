# Diagnosing a prompt

Find the first place a reasonable reader could comply and still fail.
Use a reported miss to narrow the repair. Compare two candidate readings
if the problem is ambiguity. Do not claim a rewrite fixed a model failure
without a new run.

| Symptom | What to check | Smallest useful repair |
| --- | --- | --- |
| Produces a plan when code was wanted | Does "suggest" compete with "implement"? | Name the deliverable and what the recipient may change. |
| Edits during a review | Does "address issues" invite fixes? | Request findings and stop before edits. |
| Preparation changes live state | Does the approval rule cover only the final save? | Check side effects before setup, import or reads and isolate the draft. |
| A verified backup overwrites newer work | Was only the checksum checked? | Reconcile with live state before applying changes. |
| The user must imagine the layout | Is approval based on a list alone? | Show the current and proposed layouts at the actual grid dimensions. |
| Reopens a decision | Is the chosen option buried in history? | State the choice and the remaining question separately. |
| Reports success despite the bug | Could a superficial check pass? | Give the failing input and expected observation. |
| Guesses a path or command | Is a concrete example mistaken for a fact? | Point to the actual source or let the agent locate the project's equivalent. |
| Overfits one file | Is a lead phrased as a hard boundary? | Keep the lead and define scope by affected behavior. |
| Wanders or loops | Is there a finite question or enough evidence to stop? | Name the decisive observation and the fallback if unavailable. |
| Returns prose to a parser | Do examples contradict the output contract? | Keep the required fields and one valid example if needed. |

A missing attachment, inaccessible tool or permission denial may fully
explain the miss. Say what input is missing. More emphatic wording cannot
supply it. Never relax a safeguard to make the prompt executable.

## Worked repair

> Clean up this product list for import.

The model turned product code `0007` into `7`. The user intended to
remove stray spaces in product names and keep every code intact.

"Clean up" leaves the affected fields open. Add one example that exposes
the difference between an identifier and a number.

> Trim leading and trailing spaces in the product name column of the
> supplied CSV. Preserve row order, headers and all other field values.
> Treat product codes as text. For example, `0007` must remain `0007`.
> Return only the CSV.

Check the repair against the reported miss. A numerically equivalent code
would now fail an explicit, observable requirement.
