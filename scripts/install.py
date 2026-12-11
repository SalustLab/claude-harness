#!/usr/bin/env python3
"""Preview, install or check the harness. Python 3.10+, standard library only."""
import argparse
import hashlib
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import tempfile
import uuid

SOURCE = Path(__file__).resolve().parents[1] / "claude"
CODEX = SOURCE.parent / "codex" / "AGENTS.md"
GEMINI = SOURCE.parent / "gemini" / "GEMINI.md"
NON_CLAUDE_SKIP = {"skill-creator"}  # Claude-specific eval tooling; other runtimes ship their own or skip it
OPTIONAL_SKILLS = {"text-humanizer"}  # installed only when explicitly requested with --with
START = b"<!-- claude-harness:start -->"
END = b"<!-- claude-harness:end -->"
HOOK = "hooks/task-gate.py"
RETIRED = ("skills/coding-skill-router",)  # earlier harness folder, removed (with backup) on install
# Files of later retired components, with the sha256 of every version the harness shipped. Only exact
# matches are removed; a changed file is a CONFLICT and files the harness never shipped are left alone.
SHIPPED = json.loads((Path(__file__).with_name("retired.json")).read_text(encoding="utf-8"))


def reject_links(path):
    """Do not follow a destination symlink or Windows directory junction."""
    for node in (path, *path.parents):
        if node.is_symlink() or getattr(node, "is_junction", lambda: False)():
            raise ValueError(f"Refusing linked destination: {node}")


def instruction_content(existing, content):
    existing.decode("utf-8-sig")  # Refuse to silently re-encode another format.
    if existing.count(START) != existing.count(END) or existing.count(START) > 1:
        raise ValueError("Malformed harness markers in existing CLAUDE.md")
    block = START + b"\n" + content.rstrip() + b"\n" + END
    if START in existing:
        first = existing.index(START)
        last = existing.index(END)
        if last < first:
            raise ValueError("Reversed harness markers in existing CLAUDE.md")
        return existing[:first] + block + existing[last + len(END):]
    separator = b"\n\n" if existing and not existing.endswith(b"\n") else b"\n" if existing else b""
    return existing + separator + block + b"\n"


def settings_content(existing, destination):
    """Add or refresh the harness Stop hook; every other setting keeps its value."""
    settings = json.loads(existing.decode("utf-8-sig")) if existing else {}
    if not isinstance(settings, dict):
        raise ValueError("settings file is not a JSON object")
    hook = {"type": "command", "timeout": 10,
            "command": f'"{Path(sys.executable).as_posix()}" "{(destination / HOOK).as_posix()}"'}
    hooks = settings.setdefault("hooks", {})
    stop = hooks.setdefault("Stop", []) if isinstance(hooks, dict) else None
    if not isinstance(stop, list) or not all(isinstance(g, dict) and isinstance(g.get("hooks", []), list) for g in stop):
        raise ValueError("settings hooks.Stop is not a list of hook groups; fix it by hand, then rerun")
    ours = [e for g in stop for e in g.get("hooks", [])
            if isinstance(e, dict) and str(e.get("command", "")).rstrip('"').endswith(HOOK)]
    if ours:
        ours[0].clear()
        ours[0].update(hook)
    else:
        stop.append({"hooks": [hook]})
    if existing and json.loads(existing.decode("utf-8-sig")) == settings:
        return existing  # already installed: keep the user's bytes and formatting
    return (json.dumps(settings, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def plan_install(destination, settings_name="settings.json", rules_home=None,
                 rules_name="AGENTS.md", adapter=CODEX, home_label="codex-home",
                 include_optional=()):
    """Plan a Claude Code install, or with rules_home a Codex/Gemini one: skills under destination
    (~/.agents) and the instructions as a managed block in rules_home/<rules_name>."""
    # Resolve OS/user aliases above the chosen config root (e.g. macOS /var),
    # but never resolve the config directory itself or its managed children.
    destination = destination.parent.resolve() / destination.name
    reject_links(destination)
    sources = sorted(p for p in SOURCE.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc")
    if not sources or not (SOURCE / "CLAUDE.md").is_file():
        raise ValueError("Harness payload missing")
    excluded_optional = OPTIONAL_SKILLS - set(include_optional)
    if excluded_optional:
        sources = [p for p in sources if not (
            p.relative_to(SOURCE).parts[0] == "skills"
            and p.relative_to(SOURCE).parts[1] in excluded_optional
        )]
    plan = []
    instructions = Path("CLAUDE.md")
    if rules_home:
        rules_home = rules_home.parent.resolve() / rules_home.name
        reject_links(rules_home)
        sources = [p for p in sources if p.relative_to(SOURCE).parts[0] == "skills"
                   and p.relative_to(SOURCE).parts[1] not in NON_CLAUDE_SKIP] + [SOURCE / "CLAUDE.md"]
        instructions = Path(rules_name)
    for source in sources:
        if source.is_symlink():
            raise ValueError(f"Refusing linked source: {source}")
        relative = source.relative_to(SOURCE)
        if relative == Path("CLAUDE.md"):
            relative = instructions
        target = (rules_home if rules_home and relative == instructions else destination) / relative
        reject_links(target)
        for ancestor in target.parents:
            if ancestor.exists() and not ancestor.is_dir():
                raise ValueError(f"Destination parent is not a directory: {ancestor}")
        if target.exists() and not target.is_file():
            raise ValueError(f"Destination is not a regular file: {target}")
        before = target.read_bytes() if target.exists() else None
        after = source.read_bytes()
        if relative == instructions:
            if rules_home:
                after = after.rstrip() + b"\n\n" + adapter.read_bytes()
            after = instruction_content(before or b"", after)
        if before == after:
            action = "SAME"
        elif before is None:
            action = "ADD"
        elif relative == instructions and START not in before:
            action = "APPEND"
        else:
            action = "CONFLICT"
        plan.append((relative, target, before, after, action))
    for root in (destination, rules_home):
        for retired in RETIRED if root else ():
            path = root / retired
            for target in [path] if path.is_file() else sorted(p for p in path.rglob("*") if p.is_file()):
                reject_links(target)
                label = target.relative_to(root) if root == destination else Path(home_label) / target.relative_to(root)
                plan.append((label, target, target.read_bytes(), None, "REMOVE"))
    for relative, versions in SHIPPED.items():
        target = destination / relative
        reject_links(target)
        if target.is_file():
            data = target.read_bytes()
            action = "REMOVE" if hashlib.sha256(data).hexdigest() in versions else "CONFLICT"
            plan.append((Path(relative), target, data, None, action))
    if rules_home:
        return plan  # Codex/Gemini have no harness hook; the closing gate is an instruction there
    target = destination / settings_name
    reject_links(target)
    before = target.read_bytes() if target.exists() else None
    after = settings_content(before, destination)
    action = "SAME" if before == after else "ADD" if before is None else "MERGE"
    plan.append((Path(settings_name), target, before, after, action))
    return plan


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".harness-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def apply_plan(destination, plan):
    destination = destination.parent.resolve() / destination.name
    # Reconcile before any write: a stale preview must not overwrite local work.
    for _, target, before, _, _ in plan:
        reject_links(target)
        current = target.read_bytes() if target.exists() else None
        if current != before:
            raise ValueError(f"Destination changed since planning: {target}")
    changed = [item for item in plan if item[4] != "SAME"]
    replaced = [item for item in changed if item[2] is not None]
    backup = None
    if replaced:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
        backup = destination / ".harness-backups" / stamp
        reject_links(backup)
        atomic_write(backup.parent / ".gitignore", b"*\n")
        for relative, _, before, _, _ in replaced:
            atomic_write(backup / relative, before)
        print(f"Backup: {backup}")
    written = []
    try:
        for _, target, before, after, _ in changed:
            reject_links(target)
            current = target.read_bytes() if target.exists() else None
            if current != before:
                raise ValueError(f"Destination changed during installation: {target}")
            if after is None:
                target.unlink()
            else:
                atomic_write(target, after)
            written.append((target, before, after))
    except (OSError, ValueError):
        # Roll back only files still containing exactly what this run wrote.
        for target, before, after in reversed(written):
            reject_links(target)
            current = target.read_bytes() if target.exists() else None
            if current == after:
                if before is None:
                    target.unlink()
                else:
                    atomic_write(target, before)
        raise
    for _, target, _, after, _ in changed:  # drop folders a retirement left empty
        if after is None:
            for folder in target.parents:
                if not folder.is_dir() or any(folder.iterdir()):
                    break
                folder.rmdir()
                if folder.parent.name == "skills":  # never climb above the retired skill folder
                    break
    return len(changed), backup


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--project", type=Path, help="Target project; installs into its .claude directory")
    scope.add_argument("--user", action="store_true", help="Install for the current user")
    parser.add_argument("--config-dir", type=Path, help="Override user config directory (only with --user)")
    runtime = parser.add_mutually_exclusive_group()
    runtime.add_argument("--codex", action="store_true",
                         help="Install for Codex instead (user scope): skills in ~/.agents/skills, rules in $CODEX_HOME/AGENTS.md")
    runtime.add_argument("--gemini", action="store_true",
                         help="Install for Gemini / Antigravity instead (user scope): skills in ~/.agents/skills, rules in $GEMINI_CONFIG_DIR/GEMINI.md (default ~/.gemini/config, Antigravity; use --config-dir ~/.gemini for Gemini CLI)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="Write the displayed plan")
    mode.add_argument("--check", action="store_true", help="Read-only verification; exit 1 if files differ")
    parser.add_argument("--force", action="store_true", help="Allow replacement of conflicts; backs up existing bytes")
    parser.add_argument("--with", dest="optional", action="append", default=[], metavar="SKILL",
                        help=f"Include an optional skill ({', '.join(sorted(OPTIONAL_SKILLS))} or all); repeatable")
    args = parser.parse_args(argv)
    if args.config_dir and not args.user:
        parser.error("--config-dir requires --user")
    if (args.codex or args.gemini) and not args.user:
        parser.error("--codex and --gemini support --user only")
    include_optional = set()
    for name in args.optional:
        if name == "all":
            include_optional.update(OPTIONAL_SKILLS)
        elif name in OPTIONAL_SKILLS:
            include_optional.add(name)
        else:
            parser.error(f"Unknown optional skill '{name}'. Available: {', '.join(sorted(OPTIONAL_SKILLS))}, all")
    rules_home = None
    rules_name = "AGENTS.md"
    adapter = CODEX
    home_label = "codex-home"
    product = "Claude Code"
    if args.project:
        project = args.project.expanduser().absolute()
        if not project.is_dir():
            parser.error("--project must be an existing directory")
        destination = project / ".claude"
        settings_name = "settings.local.json"  # absolute local paths stay out of the shared project settings
    elif args.codex:
        settings_name = None
        destination = Path.home() / ".agents"
        rules_home = (args.config_dir or Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")).expanduser().absolute()
        product = "Codex"
    elif args.gemini:
        settings_name = None
        destination = Path.home() / ".agents"
        rules_home = (args.config_dir or Path(os.environ.get("GEMINI_CONFIG_DIR") or Path.home() / ".gemini" / "config")).expanduser().absolute()
        rules_name = "GEMINI.md"
        adapter = GEMINI
        home_label = "gemini-home"
        product = "Gemini / Antigravity"
    else:
        settings_name = "settings.json"
        destination = (args.config_dir or Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")).expanduser().absolute()
    try:
        for root in filter(None, (destination, rules_home)):
            if root.resolve().is_relative_to(SOURCE.parent) or SOURCE.parent.is_relative_to(root.resolve()):
                raise ValueError("Target must be separate from the harness checkout")
        plan = plan_install(destination, settings_name, rules_home, rules_name, adapter, home_label,
                            include_optional=include_optional)
        print(f"Target: {destination}")
        for relative, _, _, _, action in plan:
            if action != "SAME":
                print(f"{action:8} {relative.as_posix()}")
        changed = sum(item[4] != "SAME" for item in plan)
        conflicts = sum(item[4] == "CONFLICT" for item in plan)
        print(f"SUMMARY changes={changed} conflicts={conflicts} same={len(plan) - changed}")
        if args.check:
            return int(changed > 0)
        if conflicts and not args.force:
            print("Conflicts preserved. Review them; use --force only for authorized replacement.")
            return 1
        if not args.apply:
            print("Preview only. Add --apply to write; no files were changed.")
            return 0
        count, _ = apply_plan(destination, plan)
        print(f"Applied {count} file changes. Restart {product} to load installed skills.")
        return 0
    except (OSError, ValueError, UnicodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
