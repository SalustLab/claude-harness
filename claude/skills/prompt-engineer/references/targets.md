# Target profiles

Use the named destination even if the current session runs elsewhere.
Select the relevant profile. If only the model name is known, assume
no particular file access, editor, context window or API controls.

## Claude Code

For a repository session, use applicable project instructions, including
CLAUDE.md where present. Give a useful starting point and distinguish
permission to inspect from permission to change files. Keep a slash
command or skill invocation only when available there and important to
the request. State the required result in ordinary language as well.

## Codex

Describe the working scope relative to the checkout and respect applicable
AGENTS.md instructions. Preserve unrelated changes. For implementation,
name the expected diff and the evidence to report. If validation requires
unavailable access, request the exact limitation and what remains unverified.
Do not assume Claude hooks, a particular sandbox or the ability to delegate.

## Gemini / Antigravity

Distinguish a repository session from a chat with supplied excerpts.
Use applicable GEMINI.md guidance when present. If the user wants a plan
or review artifact, specify its contents and where it should be returned.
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
