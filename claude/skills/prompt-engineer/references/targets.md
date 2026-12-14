# Target profiles

Use the named destination even if the current session runs elsewhere.
Select the relevant profile. If only the model name is known, assume
no particular file access, editor, context window or API controls.

## Project rules

In the same checkout, cite the instructions the recipient loads
(AGENTS.md, CLAUDE.md or GEMINI.md, as applicable). Highlight only
constraints that govern this decision. If loading is uncertain, point
to the relevant file. If the recipient cannot access it, include the
necessary rules explicitly.

## Claude Code

Give a useful starting point and distinguish inspection from edits.
Keep a slash command or skill invocation only when available there and
important to the request. State the result in ordinary language as well.

## Codex

Describe scope relative to the checkout. Preserve unrelated changes.
For implementation, name the expected diff and evidence to report.
If access limits validation, ask what remains unverified and why.
Do not assume Claude hooks, a particular sandbox or the ability to delegate.

## Gemini / Antigravity

Distinguish a repository session from a chat with supplied excerpts.
For a plan or review artifact, specify its contents and destination.
Do not assume a particular UI mode, browser, artifact writer or terminal.
If an action needs approval, preserve the decision point in plain text.

## General LLM or unknown host

Make the prompt portable. Put essential context beside the task and delimit
source material when it could be mistaken for instructions. Refer only to
inputs the recipient can access. For a chat with no tools, request analysis
of supplied material and identify any missing evidence. Do not promise
execution. If a required edit needs a different environment, flag the gap
instead of quietly changing the deliverable.

## Porting example

A Codex prompt asks the agent to inspect a search component and plan a
keyboard interaction using a convention from AGENTS.md. The user is moving
to a Gemini chat with no repository access. They supplied the component
excerpt and the convention that Escape closes the menu before clearing text.

> Using the search component excerpt below, plan the Escape key behavior.
> With the menu open, Escape should close it and preserve the query.
> With the menu closed, Escape should clear the query. Describe how to
> verify both states and flag any missing context. Return a plan only.

Include the supplied excerpt with the prompt. A mechanical filename
substitution would lose the rule. If an essential convention is hidden
behind a command, obtain its definition before replacing it.
