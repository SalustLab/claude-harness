#!/usr/bin/env python3
"""Stop hook: ask once for the closing Task gate when this turn edited files without it.

No model call. Reads the hook input (stdin JSON) and the session transcript, looks only at the
current turn (since the last user prompt), and blocks the stop once when that turn used a file-editing
tool after the last release-readiness invocation. The model then runs the gate or states that the
change added no behavior. Python 3.10+, standard library only. Any error lets the stop through.
"""
import json
from pathlib import Path
import re
import sys

EDIT_TOOLS = {"Edit", "MultiEdit", "Write", "NotebookEdit"}
SHELL_TOOLS = {"Bash", "PowerShell"}
# shortcut: a heuristic for shell commands that write files (redirect to a file, in-place edits, file
# cmdlets); a false positive costs one extra "no behavior change" line, a miss skips the gate.
SHELL_WRITE = re.compile(
    r"(?<![0-9&<>=-])>>?\s*(?!&|\s*/dev/null|\s*\$null|\s*nul\b)[\"']?[\w.~/\\$-]"
    r"|\bsed\s+(-\w+\s+)*(-i|--in-place)|\bperl\s+-\w*i|\btee\b|\b(cp|mv|rm|touch|patch)\s|\bgit\s+apply\b"
    r"|\b(Set-Content|Add-Content|Out-File|New-Item|Copy-Item|Move-Item|Remove-Item)\b",
    re.IGNORECASE,
)
HEREDOC_BODY = re.compile(r"(<<-?\s*['\"]?(\w+)['\"]?[^\n]*\n).*?\n\s*\2\b", re.DOTALL)
ASSIGNMENT = re.compile(r"(?:^|[;&|\s])([A-Za-z_]\w*)=[\"']?([^\s\"';&|]+)")
SEGMENT_END = re.compile(r"\n|&&|\|\||;|\|")
SCRATCH = re.compile(r"/tmp/|\btemp\b|scratchpad|\$TEMP|\$env:TEMP|\bmktemp\b", re.IGNORECASE)


def shell_writes(command):
    """True when a shell command likely writes project files (heredoc bodies and temp targets ignored)."""
    command = HEREDOC_BODY.sub(r"\1", command)
    for name, value in ASSIGNMENT.findall(command):  # S=/tmp/x ... > "$S/f" writes to a temp path
        command = re.sub(r"\$\{?" + name + r"\b\}?", lambda _: value, command)
    # shortcut: a write is ignored when the rest of its command segment names a temp path
    return any(not SCRATCH.search(SEGMENT_END.split(command[m.start():], 1)[0]) for m in SHELL_WRITE.finditer(command))
REASON = (
    "Closing Task gate: this turn edited files and release-readiness has not run since. If the "
    "edits add or change behavior, invoke the release-readiness skill at the Task level before the "
    "final report. If they are a narrow mechanical change with no new behavior, say so in one line "
    "and stop."
)


def is_prompt(entry):
    """A user entry typed by the user (not a tool result or an injected meta message)."""
    if entry.get("type") != "user" or entry.get("isMeta") or entry.get("isSidechain") or entry.get("isCompactSummary"):
        return False
    content = (entry.get("message") or {}).get("content")
    if isinstance(content, str):
        return True
    return isinstance(content, list) and not any(
        isinstance(b, dict) and b.get("type") == "tool_result" for b in content)


AGENT_ID = re.compile(r"^[\w-]+$")


def _subagent_edited(subagents_dir, agent_id):
    """True when a subagent transcript from this turn used an edit tool or writing shell command."""
    if not subagents_dir or not AGENT_ID.match(agent_id):
        return False
    path = Path(subagents_dir) / f"agent-{agent_id}.jsonl"
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                if entry.get("type") != "assistant":
                    continue
                for block in (entry.get("message") or {}).get("content") or []:
                    if not isinstance(block, dict) or block.get("type") != "tool_use":
                        continue
                    name = block.get("name")
                    inp = block.get("input") or {}
                    if name in EDIT_TOOLS or (name in SHELL_TOOLS and shell_writes(str(inp.get("command", "")))):
                        return True
    except OSError:
        return False
    return False


def needs_gate(lines, subagents_dir=None):
    """True when the current turn edited files (directly or via subagent) after the last release-readiness call."""
    pending = False
    turn_agents = []
    for line in lines:
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if is_prompt(entry):
            pending = False  # a new turn starts; earlier turns were already gated or declined
            turn_agents.clear()
            continue
        if entry.get("type") == "user" and not entry.get("isSidechain"):
            tur = entry.get("toolUseResult")
            if isinstance(tur, dict) and isinstance(tur.get("agentId"), str):
                turn_agents.append(tur["agentId"])
            continue
        if entry.get("type") != "assistant" or entry.get("isSidechain"):
            continue
        for block in (entry.get("message") or {}).get("content") or []:
            if not isinstance(block, dict) or block.get("type") != "tool_use":
                continue
            name = block.get("name")
            inp = block.get("input") or {}
            if name in EDIT_TOOLS or (name in SHELL_TOOLS and shell_writes(str(inp.get("command", "")))):
                pending = True
            elif name == "Skill" and "release-readiness" in str(inp.get("skill", "")):
                pending = False
                turn_agents.clear()
    if pending:
        return True
    return any(_subagent_edited(subagents_dir, aid) for aid in dict.fromkeys(turn_agents))


def main():
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
        if data.get("stop_hook_active"):
            return 0  # already continued once because of a Stop hook: never loop
        transcript_path = Path(data["transcript_path"])
        subagents_dir = transcript_path.with_suffix("") / "subagents"
        with open(transcript_path, encoding="utf-8", errors="replace") as transcript:
            if needs_gate(transcript, subagents_dir=subagents_dir):
                print(json.dumps({"decision": "block", "reason": REASON}))
    except Exception:  # a broken gate must never trap the session
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
