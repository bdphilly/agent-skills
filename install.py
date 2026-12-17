"""Install the seven presets and eight skills for Codex, Claude Code, or both."""
import argparse
import hashlib
import os
from pathlib import Path
import sys
import tempfile

if sys.version_info < (3, 11):
    sys.exit("Use Python 3.11 or newer to run this installer.")
import tomllib

ROOT = Path(__file__).resolve().parent
NAMES = ("keep-going", "supervisor", "worker", "reviewer", "deep-review", "council", "resume-work", "merge-to-main")
COMMANDS = ("mode-autonomous", "mode-swarm", "mode-backlog", "mode-deep-review", "mode-council", "mode-resume", "mode-10x")
# Unmodified SKILL.md files from earlier releases can be upgraded in place.
ORIGINAL = {
    # Original three-slot release
    "reviewer": {"0fd1fb5f722db4c4d384726b060c1cad513d6fd0d23d4706c1a486916ea9b7bc",
                 "1453ce93d0f85dfc24edb919c5cdb06ae05271c4a983728ab1c57b7f8749ac2c"},
    "supervisor": {"26b11260c53b10bbd03bc82be795c342e60e232b20a22c8e2e7e554ea4c274a0",
                   "aada11a683c81278d225abcf11bbf56d2839f23bf192368e8548e5cef06d1e88"},
    "worker": {"e69b289dd508253242fd6c392835ae69bdfd5080ca9934c28ce7054866226216",
               "2ebefb866eac669e093da7511112f021a72291c39bf4f9e6060826492873fcd9"},
    # Codex-only six-slot release
    "council": {"0567dca5e95c84e52b3a9f283955296ac16b8652b889361e822ece8db7f8f572"},
    "deep-review": {"2f0dc651391ec1377b79689f39c4b86414254c799200d7a8f210c297c723b65f"},
    "keep-going": {"8bdf2ef46d1c6b674b42f1b0435429f3e4412cf57751f6df634193178ac25d87"},
    "resume-work": {"af42d376c94f5199daaf6c9e801b4c8b3b383ec10ca948b0a98062e1ec0f54eb"},
}


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        temp = Path(out.name)
        out.write(data)
    try:
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def check_path(home, relative):
    path = home
    for piece in relative.parts:
        path = path / piece
        if path.is_symlink():
            sys.exit(f"Resolve the symlink before installing: {path}")
    if path.exists() and not path.is_file():
        sys.exit(f"Expected a regular file at {path}")
    return path.read_bytes() if path.exists() else None


def plan_files(home, pairs, updates, conflicts):
    """pairs: (relative target path, source path, skill name or None)."""
    for rel, source, name in pairs:
        new = source.read_bytes()
        old = check_path(home, rel)
        if old == new:
            continue
        if old is not None and not (
            name and hashlib.sha256(old).hexdigest() in ORIGINAL.get(name, ())
        ):
            conflicts.append(str(home / rel))
        else:
            updates[rel] = (old, new)


def plan_claude(home):
    updates, conflicts = {}, []
    pairs = [(Path("skills", n, "SKILL.md"), ROOT / "skills" / n / "SKILL.md", n) for n in NAMES]
    pairs += [(Path("commands", f"{c}.md"), ROOT / "commands" / f"{c}.md", None) for c in COMMANDS]
    plan_files(home, pairs, updates, conflicts)
    if conflicts:
        sys.exit("Conflicts found. No changes made. Review these entries first:\n" + "\n".join(conflicts))
    return updates


def plan_codex(home):
    updates, conflicts = {}, []
    pairs = []
    for name in NAMES:
        pairs.append((Path("skills", name, "SKILL.md"), ROOT / "skills" / name / "SKILL.md", name))
        rel = Path("skills", name, "agents", "openai.yaml")
        pairs.append((rel, ROOT / rel, None))
    plan_files(home, pairs, updates, conflicts)

    config = Path("config.toml")
    old = check_path(home, config)
    merged = old or b""
    parsed = tomllib.loads(merged.decode())
    slots = parsed.setdefault("tui", {}).setdefault("presets", {})
    source = (ROOT / "presets.toml").read_text(encoding="utf-8")
    wanted = tomllib.loads(source)["tui"]["presets"]
    if set(wanted) != set("1234567"):
        sys.exit("Expected slots 1 through 7 in presets.toml")
    for block in source.split("[tui.presets.")[1:]:
        key = block.split("]", 1)[0]
        if key in slots:
            if slots[key] != wanted[key]:
                conflicts.append(f"preset {key} in {home / config}")
        else:
            slots[key] = wanted[key]
            merged += ("\n[tui.presets." + block.rstrip() + "\n").encode()
    if conflicts:
        sys.exit("Conflicts found. No changes made. Review these entries first:\n" + "\n".join(conflicts))
    if tomllib.loads(merged.decode()) != parsed or any(slots.get(k) != v for k, v in wanted.items()):
        sys.exit("Could not verify the configuration merge. No changes made.")
    if merged != old:
        updates[config] = (old, merged)
    return updates


def install(target, home, preview):
    updates = (plan_codex if target == "codex" else plan_claude)(home)
    label = "Codex" if target == "codex" else "Claude Code"
    print(f"{label} home:", home)
    if not updates:
        print("All seven presets and eight skills are already installed.")
        return
    for rel, (before, _) in updates.items():
        print("Update" if before is not None else "Add", rel)
    if preview:
        print("Preview only. No changes made.")
        return

    home.mkdir(parents=True, exist_ok=True)
    existing = [rel for rel, (before, _) in updates.items() if before is not None]
    if existing:
        backup = Path(tempfile.mkdtemp(prefix="before-agent-presets-", dir=home))
        print("Backup:", backup)
        for rel in existing:
            atomic_write(backup / rel, updates[rel][0])

    written = []
    try:
        for rel, (before, after) in updates.items():
            if check_path(home, rel) != before:
                sys.exit(f"File changed during setup: {rel}")
            atomic_write(home / rel, after)
            written.append(rel)
    except BaseException:
        for rel in reversed(written):
            before, after = updates[rel]
            if check_path(home, rel) != after:
                continue
            if before is None:
                (home / rel).unlink()
            else:
                atomic_write(home / rel, before)
        raise
    if target == "codex":
        print("Installed. Start a fresh Codex CLI session and type /presets.")
    else:
        print("Installed. Start a fresh Claude Code session and type /mode- to see the presets.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="preview without writing")
    parser.add_argument("--target", choices=("codex", "claude", "both"), default="codex",
                        help="which agent to install for (default: codex)")
    parser.add_argument("--home", type=Path, help="Codex or Claude home; only with a single target")
    parser.add_argument("--claude-home", type=Path, help="Claude Code home when --target both")
    args = parser.parse_args()
    targets = ("codex", "claude") if args.target == "both" else (args.target,)
    if args.home and len(targets) > 1:
        sys.exit("Use --home with a single --target, or --claude-home with --target both.")
    defaults = {
        "codex": Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex"),
        "claude": args.claude_home or Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude"),
    }
    if os.name == "posix":
        os.umask(0o077)
    try:
        for target in targets:
            install(target, (args.home or defaults[target]).expanduser().resolve(), args.dry_run)
    except (OSError, ValueError) as error:
        sys.exit(str(error))
