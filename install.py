"""Install the bundled Codex skills offline. Requires Python 3.10 or newer."""
import argparse
import os
import shutil
import stat
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAMES = ("clear-talk-zh", "talk-normal", "humanizer-zh")
START = b"<!-- clear-talk-zh:begin -->"
END = b"<!-- clear-talk-zh:end -->"


def bundle():
    files = {}
    for name in NAMES:
        src = ROOT / "skills" / name
        entries = {Path("SKILL.md"): (src / "SKILL.md").read_bytes(),
                   Path("agents/openai.yaml"): (src / "agents/openai.yaml").read_bytes()}
        if name == "talk-normal":
            entries[Path("references/prompt.md")] = (src / "references/prompt.md").read_bytes()
        if name != "clear-talk-zh":
            entries[Path("LICENSE")] = (src / "LICENSE").read_bytes()
        else:
            entries[Path("LICENSE")] = (ROOT / "LICENSE").read_bytes()
        entries[Path("THIRD_PARTY_NOTICES.md")] = (ROOT / "THIRD_PARTY_NOTICES.md").read_bytes()
        files[name] = entries
    return files


def global_block():
    text = (ROOT / "skills/clear-talk-zh/SKILL.md").read_text(encoding="utf-8")
    body = text.split("\n---\n", 1)[1].strip()
    return b"\n" + START + b"\n" + body.encode("utf-8") + b"\n" + END + b"\n"


def regular(path):
    if path.is_symlink() or (path.exists() and
            getattr(path.lstat(), "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
        raise ValueError(f"Link or junction, refusing to change: {path}")


def tree(path):
    regular(path)
    if not path.is_dir():
        raise ValueError(f"Expected directory: {path}")
    data = {}
    for item in path.rglob("*"):
        regular(item)
        if not item.is_dir():
            if not item.is_file():
                raise ValueError(f"Not a regular file: {item}")
            data[item.relative_to(path)] = item.read_bytes()
    return data


def atomic_write(path, data):
    mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o600
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        try:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
            os.chmod(tmp, mode)
        except Exception:
            f.close()
            tmp.unlink(missing_ok=True)
            raise
    try:
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def install(home, action="install"):
    home = home.expanduser().absolute()
    agent = home / "AGENTS.md"
    skills = home / "skills"
    for item in (home, skills, agent):
        regular(item)
    if action != "uninstall" and (home / "AGENTS.override.md").exists():
        raise ValueError("AGENTS.override.md exists. Review global overrides before installing.")
    original = agent.read_bytes() if agent.exists() else b""
    original.decode("utf-8")
    block = global_block()
    present = block in original
    if any(original.count(m) != int(present) for m in (START, END)):
        raise ValueError("Different or edited managed block. Preserve it and resolve manually.")
    changes = {}
    for name, files in bundle().items():
        dst = skills / name
        regular(dst)
        if dst.exists():
            if not present or tree(dst) != files:
                raise ValueError(f"Existing or edited skill left untouched: {dst}")
            if action == "uninstall":
                changes[dst] = files
        elif action != "uninstall":
            changes[dst] = files
    if action == "check":
        if not present or changes:
            raise ValueError("Incomplete installation or missing global rules.")
        print("OK: 3 skills and 1 global block.")
        return
    updated = (original.replace(block, b"", 1) if action == "uninstall"
               else original if present else original + block)
    if not changes and updated == original:
        print("No changes needed.")
        return
    print(f"{action}: {agent} | skills: {', '.join(d.name for d in changes)}")
    if action == "dry-run":
        return
    home.mkdir(parents=True, exist_ok=True)
    skills.mkdir(exist_ok=True)
    backup = Path(tempfile.mkdtemp(prefix="clear-talk-zh-backup-", dir=home))
    if agent.exists():
        shutil.copy2(agent, backup / "AGENTS.md")
    print(f"Backup: {backup}")
    moved = []
    try:
        for dst, files in changes.items():
            temp = backup / dst.name
            if action == "uninstall":
                dst.rename(temp)
            else:
                temp.mkdir()
                for rel, data in files.items():
                    f = temp / rel
                    f.parent.mkdir(parents=True, exist_ok=True)
                    f.write_bytes(data)
                if dst.exists():
                    raise ValueError(f"Destination changed: {dst}")
                temp.rename(dst)
            moved.append((dst, temp))
        if (agent.read_bytes() if agent.exists() else b"") != original:
            raise ValueError("AGENTS.md changed during installation.")
        if original != updated:
            atomic_write(agent, updated)
    except Exception:
        for dst, temp in reversed(moved):
            if action == "uninstall":
                temp.rename(dst)
            else:
                dst.rename(temp)
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", type=Path,
                        default=Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex"))
    modes = parser.add_mutually_exclusive_group()
    for option in ("check", "dry-run", "uninstall"):
        modes.add_argument("--" + option, action="store_const", const=option, dest="mode")
    args = parser.parse_args()
    try:
        install(args.home, args.mode or "install")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Stopped: {error}\n")
