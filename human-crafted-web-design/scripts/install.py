#!/usr/bin/env python3
"""Install Human-Crafted Web Design, embedded skills, and native specialist agents."""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

SOURCE_ROOT = Path(__file__).resolve().parents[1]
EMBEDDED_SKILLS = SOURCE_ROOT / "skills"
AGENT_ROOT = SOURCE_ROOT / "agents"


def copy_tree(source: Path, destination: Path, force: bool, counters: dict[str, int]) -> None:
    if not source.exists():
        return
    for item in source.rglob("*"):
        if not item.is_file():
            continue
        relative = item.relative_to(source)
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        # Running the installer from an already-installed skill can make source
        # and destination identical. Never attempt to overwrite a file with itself.
        if item.resolve() == target.resolve():
            counters["skipped"] += 1
            continue
        existed = target.exists()
        if existed and not force:
            counters["skipped"] += 1
            continue
        shutil.copy2(item, target)
        counters["updated" if existed else "created"] += 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", default=".", help="Project root to install into (default: current directory)")
    parser.add_argument("--platform", choices=("codex", "claude", "both"), default="both")
    parser.add_argument("--force", action="store_true", help="Replace existing files; default behavior preserves them")
    args = parser.parse_args()

    target = Path(args.target).expanduser().resolve()
    if not target.exists() or not target.is_dir():
        parser.error(f"Target directory does not exist or is not a directory: {target}")

    platforms = ("codex", "claude") if args.platform == "both" else (args.platform,)
    counters = {"created": 0, "updated": 0, "skipped": 0}

    for platform in platforms:
        if platform == "codex":
            skill_home = target / ".agents" / "skills"
            agent_home = target / ".codex" / "agents"
            agent_source = AGENT_ROOT / "codex"
        else:
            skill_home = target / ".claude" / "skills"
            agent_home = target / ".claude" / "agents"
            agent_source = AGENT_ROOT / "claude"

        # Install the complete primary skill bundle.
        copy_tree(SOURCE_ROOT, skill_home / "human-crafted-web-design", args.force, counters)

        # Export nested skills as discoverable sibling skills.
        if EMBEDDED_SKILLS.exists():
            for skill_dir in sorted(p for p in EMBEDDED_SKILLS.iterdir() if p.is_dir()):
                copy_tree(skill_dir, skill_home / skill_dir.name, args.force, counters)

        # Install only the native agent format understood by this client.
        copy_tree(agent_source, agent_home, args.force, counters)

    print(f"Target: {target}")
    print(f"Platform(s): {', '.join(platforms)}")
    print(f"Created: {counters['created']} | Updated: {counters['updated']} | Preserved existing: {counters['skipped']}")
    print("Restart/reload the coding agent so it discovers the installed skills and subagents.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
