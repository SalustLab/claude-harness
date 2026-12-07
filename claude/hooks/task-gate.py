#!/usr/bin/env python3
"""Stop hook: ask once for the closing Task gate when this turn edited files without it.

No model call. Reads the hook input (stdin JSON) and the session transcript, looks only at the
current turn (since the last user prompt), and blocks the stop once when that turn used a file-editing
tool after the last release-readiness invocation. The model then runs the gate or states that the
change added no behavior. Python 3.10+, standard library only. Any error lets the stop through.
"""
import json
import sys

EDIT_TOOLS = {"Edit", "MultiEdit", "Write", "NotebookEdit"}
REASON = (
    "Closing Task gate: this turn edited files and release-readiness has not run since. If the "
    "edits add or change behavior, invoke the release-readiness skill at the Task level before the "
    "final report. If they are a narrow mechanical change with no new behavior, say so in one line "
    "and stop."
)


def is_prompt(entry):
    """A user entry typed by the user (not a tool result or an injected meta message)."""
    if entry.get("type") != "user" or entry.get("isMeta") or entry.get("isSidechain"):
        return False
    content = (entry.get("message") or {}).get("content")
    if isinstance(content, str):
        return True
    return isinstance(content, list) and not any(
        isinstance(b, dict) and b.get("type") == "tool_result" for b in content)


def needs_gate(lines):
    """True when the current turn edited files after the last release-readiness call."""
    pending = False
    for line in lines:
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if is_prompt(entry):
            pending = False  # a new turn starts; earlier turns were already gated or declined
            continue
        if entry.get("type") != "assistant" or entry.get("isSidechain"):
            continue  # shortcut: edits made inside subagents are not seen; extend if that matters
        for block in (entry.get("message") or {}).get("content") or []:
            if not isinstance(block, dict) or block.get("type") != "tool_use":
                continue
            name = block.get("name")
            if name in EDIT_TOOLS:
                pending = True
            elif name == "Skill" and "release-readiness" in str((block.get("input") or {}).get("skill", "")):
                pending = False
    return pending


def main():
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
        if data.get("stop_hook_active"):
            return 0  # already continued once because of a Stop hook: never loop
        with open(data["transcript_path"], encoding="utf-8", errors="replace") as transcript:
            if needs_gate(transcript):
                print(json.dumps({"decision": "block", "reason": REASON}))
    except Exception:  # a broken gate must never trap the session
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
