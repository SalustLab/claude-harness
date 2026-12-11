"""Isolated integration checks; never read or write the real Claude profile."""
import hashlib
import importlib.util
import json
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "install.py"
spec = importlib.util.spec_from_file_location("harness_install", SCRIPT)
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)
SKILLS = len(list(installer.SOURCE.glob("skills/*/SKILL.md"))) - len(installer.OPTIONAL_SKILLS)
PORTABLE = SKILLS - len(installer.NON_CLAUDE_SKIP)


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name) / "project with spaces"
        self.project.mkdir()
        self.config = self.project / ".claude"

    def run_install(self, *args, code=0):
        result = subprocess.run([sys.executable, str(SCRIPT), "--project", str(self.project), *args],
                                capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result

    def snapshot(self):
        return {p.relative_to(self.project): p.read_bytes()
                for p in self.project.rglob("*") if p.is_file()}

    def test_preview_and_check_never_write(self):
        self.run_install()
        self.run_install("--check", code=1)
        self.assertFalse(self.config.exists())

    def test_install_is_idempotent_and_preserves_unmanaged_files(self):
        self.config.mkdir()
        settings = self.config / "settings.json"
        settings.write_bytes(b'{"permissions":{"defaultMode":"default"}}\n')
        other = self.config / "skills" / "my-skill" / "SKILL.md"
        other.parent.mkdir(parents=True)
        other.write_bytes(b"My own skill\n")
        self.run_install("--apply")
        before = self.snapshot()
        self.run_install("--check")
        self.run_install("--apply")
        self.assertEqual(before, self.snapshot())
        self.assertEqual(settings.read_bytes(), b'{"permissions":{"defaultMode":"default"}}\n')
        self.assertEqual(other.read_bytes(), b"My own skill\n")
        self.assertEqual(len(list((self.config / "skills").glob("*/SKILL.md"))), SKILLS + 1)
        self.assertFalse((self.config / ".harness-backups").exists())

    def test_existing_instructions_survive_and_have_exact_backup(self):
        self.config.mkdir()
        own = "# Local rules\r\nNão alterar minhas configurações.\r\n".encode("utf-8")
        instructions = self.config / "CLAUDE.md"
        instructions.write_bytes(own)
        self.run_install("--apply")
        self.assertTrue(instructions.read_bytes().startswith(own))
        self.assertEqual(instructions.read_bytes().count(installer.START), 1)
        backups = list((self.config / ".harness-backups").glob("*/CLAUDE.md"))
        self.assertEqual([p.read_bytes() for p in backups], [own])
        self.run_install("--check")

    def test_stop_hook_is_merged_once_into_local_settings(self):
        self.config.mkdir()
        local = self.config / "settings.local.json"
        local.write_text('{"model": "x", "hooks": {"Stop": [{"hooks": [{"type": "command", "command": "mine"}]}]}}',
                         encoding="utf-8")
        self.run_install("--apply")
        settings = json.loads(local.read_text(encoding="utf-8"))
        self.assertEqual(settings["model"], "x")
        commands = [h["command"] for g in settings["hooks"]["Stop"] for h in g["hooks"]]
        self.assertEqual(commands[0], "mine")
        self.assertEqual(sum("task-gate.py" in c for c in commands), 1)
        self.assertIn((self.config.resolve() / "hooks" / "task-gate.py").as_posix(), commands[1])
        self.assertFalse((self.config / "settings.json").exists())
        self.run_install("--apply")
        self.run_install("--check")

    def test_retired_router_is_removed_with_backup(self):
        old = self.config / "skills" / "coding-skill-router" / "SKILL.md"
        old.parent.mkdir(parents=True)
        old.write_bytes(b"old router")
        self.run_install("--apply")
        self.assertFalse(old.exists())
        self.assertFalse(old.parent.exists())
        self.assertTrue((self.config / "skills").is_dir())
        backups = list((self.config / ".harness-backups").glob("*/skills/coding-skill-router/SKILL.md"))
        self.assertEqual([b.read_bytes() for b in backups], [b"old router"])

    def test_retired_paths_are_not_shipped(self):
        retired = [*installer.RETIRED, *installer.SHIPPED]
        self.assertEqual([r for r in retired if (installer.SOURCE / r).exists()], [])

    def test_only_shipped_bytes_of_a_retired_skill_are_removed(self):
        shipped = b"harness tdd v1"
        versions = {"skills/tdd/SKILL.md": [hashlib.sha256(shipped).hexdigest()],
                    "skills/tdd/LICENSE": [hashlib.sha256(b"license").hexdigest()]}
        skill = self.config / "skills" / "tdd"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_bytes(shipped)
        (skill / "LICENSE").write_bytes(b"my edited license")
        (skill / "notes.md").write_bytes(b"my own notes")
        with patch.object(installer, "SHIPPED", versions):
            plan = installer.plan_install(self.config, "settings.local.json")
            actions = {p[0].as_posix(): p[4] for p in plan if p[0].as_posix().startswith("skills/tdd/")}
            self.assertEqual(actions, {"skills/tdd/SKILL.md": "REMOVE", "skills/tdd/LICENSE": "CONFLICT"})
            installer.apply_plan(self.config, plan)  # what --force applies
        self.assertFalse((skill / "SKILL.md").exists() or (skill / "LICENSE").exists())
        self.assertEqual((skill / "notes.md").read_bytes(), b"my own notes")

    def test_user_skills_in_runtime_homes_are_not_retired(self):
        home = Path(self.temp.name) / "home-own"
        own = home / ".gemini" / "config" / "skills" / "tdd" / "SKILL.md"
        own.parent.mkdir(parents=True)
        own.write_bytes(b"my own tdd skill")
        env = dict(os.environ, USERPROFILE=str(home), HOME=str(home),
                   GEMINI_CONFIG_DIR=str(home / ".gemini" / "config"))
        result = subprocess.run([sys.executable, str(SCRIPT), "--user", "--gemini", "--apply"], env=env,
                                capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(own.read_bytes(), b"my own tdd skill")

    def test_retired_single_file_is_removed_and_its_kept_skill_stays(self):
        with patch.object(installer, "RETIRED", ("skills/diagnose/old-helper.sh",)):
            old = self.config / "skills" / "diagnose" / "old-helper.sh"
            old.parent.mkdir(parents=True)
            old.write_bytes(b"old helper")
            plan = installer.plan_install(self.config, "settings.local.json")
            self.assertIn((Path("skills/diagnose/old-helper.sh"), "REMOVE"), [(p[0], p[4]) for p in plan])
            installer.apply_plan(self.config, plan)
        self.assertFalse(old.exists())
        self.assertTrue((self.config / "skills" / "diagnose" / "SKILL.md").is_file())
        backups = list((self.config / ".harness-backups").glob("*/skills/diagnose/old-helper.sh"))
        self.assertEqual([b.read_bytes() for b in backups], [b"old helper"])

    def test_codex_install_uses_native_paths_and_keeps_local_rules(self):
        home = Path(self.temp.name) / "home"
        codex = home / ".codex"
        old = codex / "skills" / "coding-skill-router" / "SKILL.md"
        native = home / ".agents" / "skills" / "coding-skill-router" / "SKILL.md"
        for path, data in ((old, b"old entry"), (native, b"native entry")):
            path.parent.mkdir(parents=True)
            path.write_bytes(data)
        (codex / "AGENTS.md").write_bytes("# Minhas regras\n".encode("utf-8"))
        env = dict(os.environ, USERPROFILE=str(home), HOME=str(home), CODEX_HOME=str(codex))
        for flag in ("--apply", "--check"):
            result = subprocess.run([sys.executable, str(SCRIPT), "--user", "--codex", flag], env=env,
                                    capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        agents = (codex / "AGENTS.md").read_text(encoding="utf-8")
        self.assertTrue(agents.startswith("# Minhas regras\n"))
        self.assertIn("## Codex", agents)
        self.assertEqual(agents.count("claude-harness:start"), 1)
        self.assertEqual(len(list((home / ".agents" / "skills").glob("*/SKILL.md"))), PORTABLE)
        self.assertFalse((home / ".agents" / "skills" / "skill-creator").exists())
        self.assertFalse(old.exists() or native.exists())
        self.assertTrue((codex / "skills").is_dir())  # cleanup stops at the retired folder
        backups = sorted(b.read_bytes() for b in (home / ".agents" / ".harness-backups").rglob("SKILL.md")
                         if "coding-skill-router" in b.parts)
        self.assertEqual(backups, [b"native entry", b"old entry"])
        self.assertFalse((home / ".agents" / "hooks").exists())
        self.assertFalse((home / ".agents" / "settings.json").exists())

    def test_gemini_install_uses_native_paths_and_keeps_local_rules(self):
        home = Path(self.temp.name) / "home-gemini"
        gemini_cfg = home / ".gemini" / "config"
        gemini_cfg.mkdir(parents=True)
        (gemini_cfg / "GEMINI.md").write_bytes("# Minhas regras\n".encode("utf-8"))
        env = dict(os.environ, USERPROFILE=str(home), HOME=str(home), GEMINI_CONFIG_DIR=str(gemini_cfg))
        for flag in ("--apply", "--check"):
            result = subprocess.run([sys.executable, str(SCRIPT), "--user", "--gemini", flag], env=env,
                                    capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        rules = (gemini_cfg / "GEMINI.md").read_text(encoding="utf-8")
        self.assertTrue(rules.startswith("# Minhas regras\n"))
        self.assertIn("## Gemini / Antigravity", rules)
        self.assertEqual(rules.count("claude-harness:start"), 1)
        self.assertEqual(len(list((home / ".agents" / "skills").glob("*/SKILL.md"))), PORTABLE)
        self.assertFalse((home / ".agents" / "skills" / "skill-creator").exists())
        self.assertFalse((home / ".agents" / "hooks").exists())
        self.assertFalse((home / ".agents" / "settings.json").exists())

    def test_unexpected_settings_shape_fails_without_writes(self):
        self.config.mkdir()
        local = self.config / "settings.local.json"
        for text in ('{"hooks": []}', '{"hooks": null}', '{"hooks": {"Stop": {}}}', '{"hooks": {"Stop": ["x"]}}'):
            local.write_text(text, encoding="utf-8")
            before = self.snapshot()
            result = self.run_install("--apply", code=1)
            self.assertIn("hooks.Stop", result.stderr)
            self.assertEqual(self.snapshot(), before)

    def test_conflict_aborts_entire_apply(self):
        skill = self.config / "skills" / "diagnose" / "SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_bytes(b"Local customization")
        before = self.snapshot()
        self.run_install("--apply", code=1)
        self.assertEqual(before, self.snapshot())
        self.assertFalse((self.config / "CLAUDE.md").exists())

    def test_force_backs_up_conflicts_and_preserves_outside_managed_block(self):
        self.run_install("--apply")
        skill = self.config / "skills" / "diagnose" / "SKILL.md"
        skill.write_bytes(b"Local customization")
        instructions = self.config / "CLAUDE.md"
        customized = b"Before\r\n" + instructions.read_bytes().replace(b"# Development harness", b"# Local edit") + b"After\r\n"
        instructions.write_bytes(customized)
        self.run_install("--apply", code=1)
        self.run_install("--force", "--apply")
        self.assertTrue(instructions.read_bytes().startswith(b"Before\r\n"))
        self.assertTrue(instructions.read_bytes().endswith(b"After\r\n"))
        backups = self.config / ".harness-backups"
        self.assertEqual([p.read_bytes() for p in backups.glob("*/skills/diagnose/SKILL.md")], [b"Local customization"])
        self.assertEqual([p.read_bytes() for p in backups.glob("*/CLAUDE.md")], [customized])
        self.run_install("--check")

    def test_malformed_markers_fail_without_writes(self):
        self.config.mkdir()
        (self.config / "CLAUDE.md").write_bytes(installer.START + b"\nIncomplete")
        before = self.snapshot()
        self.run_install("--force", "--apply", code=1)
        self.assertEqual(before, self.snapshot())

    def test_user_scope_respects_config_directory_environment(self):
        target = Path(self.temp.name) / "isolated user config"
        environment = dict(os.environ, CLAUDE_CONFIG_DIR=str(target))
        for flag in ("--apply", "--check"):
            result = subprocess.run([sys.executable, str(SCRIPT), "--user", flag], env=environment,
                                    capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue((target / "skills" / "diagnose" / "SKILL.md").is_file())

    def test_linked_destination_is_rejected(self):
        outside = Path(self.temp.name) / "outside"
        outside.mkdir()
        try:
            self.config.symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest("Symlink creation is not available on this host")
        self.run_install("--apply", code=1)
        self.assertEqual(list(outside.iterdir()), [])

    def test_parent_alias_is_resolved_without_following_config_links(self):
        alias = Path(self.temp.name) / "project alias"
        try:
            alias.symlink_to(self.project, target_is_directory=True)
        except OSError:
            self.skipTest("Symlink creation is not available on this host")
        result = subprocess.run([sys.executable, str(SCRIPT), "--project", str(alias), "--apply"],
                                capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.run_install("--check")

    def test_changed_destination_is_not_overwritten(self):
        self.config.mkdir()
        instructions = self.config / "CLAUDE.md"
        instructions.write_bytes(b"Original")
        plan = installer.plan_install(self.config)
        instructions.write_bytes(b"Concurrent edit")
        with self.assertRaises(ValueError):
            installer.apply_plan(self.config, plan)
        self.assertEqual(instructions.read_bytes(), b"Concurrent edit")
        self.assertFalse((self.config / "skills").exists())

    def test_partial_write_failure_restores_existing_bytes(self):
        self.config.mkdir()
        instructions = self.config / "CLAUDE.md"
        instructions.write_bytes(b"Original rules")
        plan = installer.plan_install(self.config)
        real_write = installer.atomic_write
        failed = False

        def fail_once(path, data):
            nonlocal failed
            if "skills" in path.parts and not failed:
                failed = True
                raise OSError("Simulated disk failure")
            real_write(path, data)

        with patch.object(installer, "atomic_write", fail_once):
            with self.assertRaises(OSError):
                installer.apply_plan(self.config, plan)
        self.assertEqual(instructions.read_bytes(), b"Original rules")
        self.assertFalse(list((self.config / "skills").rglob("SKILL.md")) if (self.config / "skills").exists() else [])

    def test_optional_skills_require_with_flag(self):
        self.run_install("--apply")
        self.assertFalse((self.config / "skills" / "text-humanizer").exists())
        self.run_install("--check")
        self.run_install("--with", "text-humanizer", "--apply")
        self.assertTrue((self.config / "skills" / "text-humanizer" / "SKILL.md").is_file())
        self.run_install("--with", "text-humanizer", "--check")
        self.run_install("--with", "all", "--check")
        self.run_install("--with", "nonexistent-skill", code=2)


if __name__ == "__main__":
    unittest.main()
