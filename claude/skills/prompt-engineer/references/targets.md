# Target profiles

Use the named destination even if the current session runs elsewhere.
Select the relevant profile. If only the model name is known, assume
no particular file access, editor, context window or API controls.

## What travels

Translate a host-specific instruction into the result it enforces.
When the rule is supplied, carry it directly. Drop the source filename,
hook or command unless the recipient actually needs and can use it.
If an essential rule is hidden behind a command, obtain its definition
before replacing it.

In a shared checkout, cite applicable instructions the destination loads
(AGENTS.md, CLAUDE.md or GEMINI.md). When access is uncertain, distinguish
a rule the recipient can look up from context only the writer has. Include
the latter. Carry any approval point even if its original hook is gone.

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

## General LLM or unknown host

Describe the operation in ordinary language. In a chat without tools,
include the needed excerpts and request only conclusions they support.
If the requested result requires unavailable access (such as applying
an edit), flag the gap before substituting a different deliverable.

## Porting example

A Codex prompt asks the agent to inspect a search component and plan a
keyboard interaction using a convention from AGENTS.md. The user is moving
to a Gemini chat with no repository access. They supplied the component
excerpt and the convention that Escape closes the menu before clearing text.

> Using the search component excerpt below, plan the Escape key behavior.
> With the menu open, Escape should close it and preserve the query.
> With the menu closed, Escape should clear the query. Describe how to
> verify both states and flag any missing context. Return a plan only.

Append the supplied excerpt. A filename substitution would lose the rule.
