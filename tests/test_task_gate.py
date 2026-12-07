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

    def test_namespaced_skill_and_bad_lines(self):
        self.assertFalse(gate.needs_gate(["not json", *lines(prompt(), tool("Edit"), tool("Skill", skill="x:release-readiness"))]))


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


if __name__ == "__main__":
    unittest.main()
