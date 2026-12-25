#!/usr/bin/env python3
"""Validate embedded Agent Skills and native specialist profile bundles."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
CODEX_DIR = ROOT / "agents" / "codex"
CLAUDE_DIR = ROOT / "agents" / "claude"
REQUIRED_REFERENCES = (
    "AGENT_ORCHESTRATION.md",
    "REFERENCE_RESEARCH.md",
    "ART_DIRECTION.md",
    "UX_PATTERNS.md",
    "DESIGN_SYSTEMS.md",
    "MOTION_CRAFT.md",
    "MOTION_SYSTEMS.md",
    "MOTION_RECIPES.md",
    "ASSET_PIPELINE.md",
    "FRONTEND_ENGINEERING.md",
    "QUALITY_GATE.md",
    "RESOURCE_CATALOG.md",
    "RESEARCH_BASIS.md",
)


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    end = text.find("\n---", 4)
    if end < 0:
        raise ValueError("unterminated YAML frontmatter")
    block = text[4:end]
    values: dict[str, str] = {}
    for key in ("name", "description"):
        match = re.search(rf"^{key}:\s*(.+?)\s*$", block, re.MULTILINE)
        if match:
            values[key] = match.group(1).strip().strip('"').strip("'")
    if not values.get("name"):
        raise ValueError("missing name")
    if not values.get("description"):
        raise ValueError("missing description")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", values["name"]):
        raise ValueError(f"invalid Agent Skills name: {values['name']}")
    return values


def check(condition: bool, message: str, errors: list[str]) -> None:
    print(("PASS " if condition else "FAIL ") + message)
    if not condition:
        errors.append(message)


def main() -> int:
    errors: list[str] = []
    main_skill = ROOT / "SKILL.md"
    try:
        main_meta = frontmatter(main_skill)
        check(main_meta["name"] == "human-crafted-web-design", "main skill frontmatter", errors)
        check("3.0.0" in main_skill.read_text(encoding="utf-8"), "main skill version is 3.0.0", errors)
    except Exception as exc:
        check(False, f"main skill frontmatter ({exc})", errors)

    embedded = sorted(SKILLS_DIR.glob("*/SKILL.md")) if SKILLS_DIR.exists() else []
    embedded_names: list[str] = []
    for path in embedded:
        try:
            embedded_names.append(frontmatter(path)["name"])
        except Exception as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
            print("FAIL " + f"{path.relative_to(ROOT)}: {exc}")
    check(len(embedded) >= 12, f"at least 12 embedded skills found ({len(embedded)})", errors)
    check(len(embedded_names) == len(set(embedded_names)), "embedded skill names are unique", errors)

    for name in REQUIRED_REFERENCES:
        check((ROOT / "references" / name).is_file(), f"reference exists: {name}", errors)

    codex_agents = sorted(CODEX_DIR.glob("*.toml")) if CODEX_DIR.exists() else []
    claude_agents = sorted(CLAUDE_DIR.glob("*.md")) if CLAUDE_DIR.exists() else []
    codex_names: list[str] = []
    for path in codex_agents:
        text = path.read_text(encoding="utf-8")
        values = {}
        for key in ("name", "description", "developer_instructions"):
            m = re.search(rf"^{key}\s*=\s*(.+)$", text, re.MULTILINE)
            if m:
                values[key] = m.group(1)
        valid = len(values) == 3
        check(valid, f"Codex profile fields: {path.name}", errors)
        if valid:
            codex_names.append(re.search(r'^name\s*=\s*"([^"]+)"', text, re.MULTILINE).group(1).replace("_", "-"))
        try:
            import tomllib  # Python 3.11+
            tomllib.loads(text)
        except ModuleNotFoundError:
            pass
        except Exception as exc:
            check(False, f"Codex TOML syntax: {path.name} ({exc})", errors)

    claude_names: list[str] = []
    for path in claude_agents:
        try:
            claude_names.append(frontmatter(path)["name"])
        except Exception as exc:
            check(False, f"Claude profile {path.name} ({exc})", errors)

    check(len(codex_agents) >= 9, f"at least 9 Codex agents found ({len(codex_agents)})", errors)
    check(len(claude_agents) >= 9, f"at least 9 Claude agents found ({len(claude_agents)})", errors)
    check(set(codex_names) == set(claude_names), "Codex and Claude agent rosters match", errors)

    installer = ROOT / "scripts" / "install.py"
    try:
        compile(installer.read_text(encoding="utf-8"), str(installer), "exec")
        check(True, "installer Python syntax", errors)
    except Exception as exc:
        check(False, f"installer Python syntax ({exc})", errors)

    print(f"\nEmbedded skills: {len(embedded)} | Codex agents: {len(codex_agents)} | Claude agents: {len(claude_agents)}")
    print("Validation: " + ("PASS" if not errors else f"FAIL ({len(errors)} issue(s))"))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
