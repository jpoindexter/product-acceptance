"""Install this checkout as per-user Codex skills without replacing other skills."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def install():
    dest = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser() / "skills"
    targets = {"product-acceptance": ROOT}
    for group in ("skills", ".companions"):
        for path in sorted((ROOT / group).glob("*/SKILL.md")):
            targets[path.parent.name] = path.parent
    pending = []
    reused = []
    for name, source in targets.items():
        link = dest / name
        if not link.is_symlink() and not link.exists():
            shared = Path.home() / ".agents" / "skills" / name
            if (source.parent == ROOT / ".companions" and (shared / "SKILL.md").is_file()
                    and (shared / "SKILL.md").read_bytes() == (source / "SKILL.md").read_bytes()):
                source = shared.resolve()
                reused.append(name)
            pending.append((link, source))
        elif link.resolve() == source:
            continue
        elif (source.parent == ROOT / ".companions" and (link / "SKILL.md").is_file()
              and (link / "SKILL.md").read_bytes() == (source / "SKILL.md").read_bytes()):
            reused.append(name)
        else:
            raise SystemExit(f"Conflict at {link}. No links created. Compare the existing skill first.")
    dest.mkdir(parents=True, exist_ok=True)
    for link, source in pending:
        link.symlink_to(source, target_is_directory=True)
    if reused:
        print("Reused identical companions:", ", ".join(reused))
    print(f"{len(targets)} skills at {dest} ({len(pending)} new links).")


if __name__ == "__main__":
    install()
