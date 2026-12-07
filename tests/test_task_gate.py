import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "claude" / "hooks" / "task-gate.py"
spec = importlib.util.spec_from_file_location("task_gate", SCRIPT)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


def prompt(text="do it"):
    return {"type": "user", "message": {"role": "user", "content": text}}


def tool(name, **inp):
    return {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": name, "input": inp}]}}


def result():
    return {"type": "user", "message": {"content": [{"type": "tool_result", "content": "ok"}]}}


def lines(*entries):
    return [json.dumps(e) for e in entries]


class NeedsGate(unittest.TestCase):
    def test_edit_without_gate_blocks(self):
        self.assertTrue(gate.needs_gate(lines(prompt(), tool("Edit", file_path="a.js"), result())))

    def test_gate_after_edit_passes(self):
        self.assertFalse(gate.needs_gate(lines(prompt(), tool("Write"), result(), tool("Skill", skill="release-readiness"))))

    def test_edit_after_gate_blocks_again(self):
        self.assertTrue(gate.needs_gate(lines(prompt(), tool("Skill", skill="release-readiness"), tool("Edit"))))

    def test_question_and_plan_turns_pass(self):
        self.assertFalse(gate.needs_gate(lines(prompt(), tool("Read", file_path="a.js"), result(), tool("Bash", command="git diff"))))

    def test_only_current_turn_counts(self):
        self.assertFalse(gate.needs_gate(lines(prompt(), tool("Edit"), result(), prompt("thanks, what does it do?"), tool("Read"))))

    def test_subagent_and_meta_entries_ignored(self):
        side = dict(tool("Edit"), isSidechain=True)
        meta = dict(prompt("hook feedback"), isMeta=True)
        self.assertFalse(gate.needs_gate(lines(prompt(), side)))
        self.assertTrue(gate.needs_gate(lines(prompt(), tool("Edit"), meta)))

    def test_shell_writes_count_as_edits(self):
        for cmd in ["cat > src/cart.js <<'EOF'\nx\nEOF", "echo hi >> notes.md", "sed -i 's/a/b/' f.js",
                    "Set-Content a.txt 'x'", "git apply fix.patch", "rm old.js",
                    "mv src/a.py src/b.py && echo temp", "sed --in-place s/a/b/ f.js", "perl -pi -e s/a/b/ f.js"]:
            self.assertTrue(gate.needs_gate(lines(prompt(), tool("Bash", command=cmd))), cmd)

    def test_shell_reads_do_not(self):
        for cmd in ["git status --short; cat src/*.js", "npm test 2>&1", "ls > /dev/null", "node -e \"a=>b\"",
                    "git diff HEAD | head", "[ $a -gt 1 ] && echo ok", "Get-Content a.txt 2>$null",
                    "python - <<'EOF'\nif a > b: print(a)\nEOF", "npm test > /tmp/out.txt", "cp a.js $TEMP/a.js",
                    'S="C:/x/scratchpad/orig" && mkdir -p "$S/src" && git show HEAD:src/a.js > "$S/src/a.js"',
                    'T=$(mktemp -d) && mkdir $T/src && git show HEAD:src/a.js > $T/src/a.js && cp test/a.test.js $T/']:
            self.assertFalse(gate.needs_gate(lines(prompt(), tool("Bash", command=cmd))), cmd)

    def test_compaction_mid_turn_keeps_pending_edit(self):
        summary = dict(prompt("This session is being continued..."), isCompactSummary=True)
        boundary = {"type": "system", "subtype": "compact_boundary"}
        self.assertTrue(gate.needs_gate(lines(prompt(), tool("Edit"), boundary, summary, tool("Read"))))

    def test_namespaced_skill_and_bad_lines(self):
        self.assertFalse(gate.needs_gate(["not json", *lines(prompt(), tool("Edit"), tool("Skill", skill="x:release-readiness"))]))

    def test_subagent_edit_blocks_and_readonly_subagent_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            sub_dir = Path(tmp) / "sess" / "subagents"
            sub_dir.mkdir(parents=True)
            (sub_dir / "agent-edit1.jsonl").write_text("\n".join(lines(tool("Edit", file_path="a.py"))), encoding="utf-8")
            (sub_dir / "agent-read1.jsonl").write_text("\n".join(lines(tool("Read", file_path="a.py"))), encoding="utf-8")
            res_edit = dict(result(), toolUseResult={"agentId": "edit1"})
            res_read = dict(result(), toolUseResult={"agentId": "read1"})
            self.assertTrue(gate.needs_gate(lines(prompt(), res_edit), subagents_dir=sub_dir))
            self.assertFalse(gate.needs_gate(lines(prompt(), res_read), subagents_dir=sub_dir))
            self.assertFalse(gate.needs_gate(
                lines(prompt(), res_edit, tool("Skill", skill="release-readiness")), subagents_dir=sub_dir))
            self.assertFalse(gate.needs_gate(
                lines(prompt(), res_edit, prompt("next question"), tool("Read")), subagents_dir=sub_dir))

    def test_subagent_invalid_id_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            sub_dir = Path(tmp) / "sess" / "subagents"
            sub_dir.mkdir(parents=True)
            res_bad = dict(result(), toolUseResult={"agentId": "../escape"})
            self.assertFalse(gate.needs_gate(lines(prompt(), res_bad), subagents_dir=sub_dir))


class Main(unittest.TestCase):
    def run_hook(self, payload):
        out = io.StringIO()
        stdin = io.TextIOWrapper(io.BytesIO(b"\xef\xbb\xbf" + json.dumps(payload).encode()))  # BOM, as PowerShell 5.1 pipes
        with mock.patch("sys.stdin", stdin), mock.patch("sys.stdout", out):
            self.assertEqual(gate.main(), 0)
        return out.getvalue()

    def test_blocks_once_then_never_loops(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "t.jsonl"
            path.write_text("\n".join(lines(prompt(), tool("Edit"))), encoding="utf-8")
            self.assertEqual(json.loads(self.run_hook({"transcript_path": str(path)}))["decision"], "block")
            self.assertEqual(self.run_hook({"transcript_path": str(path), "stop_hook_active": True}), "")

    def test_errors_let_the_stop_through(self):
        self.assertEqual(self.run_hook({"transcript_path": "missing.jsonl"}), "")

    def test_main_detects_subagent_edit_from_transcript_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp) / "abc123.jsonl"
            sub_dir = Path(tmp) / "abc123" / "subagents"
            sub_dir.mkdir(parents=True)
            (sub_dir / "agent-sub42.jsonl").write_text("\n".join(lines(tool("Write", file_path="x.py"))), encoding="utf-8")
            res = dict(result(), toolUseResult={"agentId": "sub42"})
            tpath.write_text("\n".join(lines(prompt(), res)), encoding="utf-8")
            self.assertEqual(json.loads(self.run_hook({"transcript_path": str(tpath)}))["decision"], "block")


if __name__ == "__main__":
    unittest.main()
