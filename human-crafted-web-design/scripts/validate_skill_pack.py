#!/usr/bin/env python3
"""Validate embedded Agent Skills and native specialist profile bundles."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
CODEX_DIR = ROOT / "agents" / "codex"
CLAUDE_DIR = ROOT / "agents" / "claude"
OPENCODE_DIR = ROOT / "agents" / "opencode"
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
    "TECHNOLOGY_RADAR.md",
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
    for key in ("name", "description", "mode"):
        match = re.search(rf"^{key}:\s*(.+?)\s*$", block, re.MULTILINE)
        if match:
            values[key] = match.group(1).strip().strip('"').strip("'")
    for key in ("name", "description"):
        if not values.get(key):
            raise ValueError(f"missing {key}")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", values["name"]):
        raise ValueError(f"invalid name: {values['name']}")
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
        check("3.1.0" in main_skill.read_text(encoding="utf-8"), "main skill version is 3.1.0", errors)
    except Exception as exc:
        check(False, f"main skill frontmatter ({exc})", errors)

    embedded = sorted(SKILLS_DIR.glob("*/SKILL.md")) if SKILLS_DIR.exists() else []
    embedded_names: list[str] = []
    for path in embedded:
        try:
            embedded_names.append(frontmatter(path)["name"])
        except Exception as exc:
            check(False, f"{path.relative_to(ROOT)}: {exc}", errors)
    check(len(embedded) == 12, f"12 embedded skills found ({len(embedded)})", errors)
    check(len(embedded_names) == len(set(embedded_names)), "embedded skill names are unique", errors)

    for name in REQUIRED_REFERENCES:
        check((ROOT / "references" / name).is_file(), f"reference exists: {name}", errors)

    codex_agents = sorted(CODEX_DIR.glob("*.toml")) if CODEX_DIR.exists() else []
    claude_agents = sorted(CLAUDE_DIR.glob("*.md")) if CLAUDE_DIR.exists() else []
    opencode_agents = sorted(OPENCODE_DIR.glob("*.md")) if OPENCODE_DIR.exists() else []

    codex_names: list[str] = []
    for path in codex_agents:
        text = path.read_text(encoding="utf-8")
        valid = all(re.search(rf"^{key}\s*=", text, re.MULTILINE) for key in ("name", "description", "developer_instructions"))
        check(bool(valid), f"Codex profile fields: {path.name}", errors)
        if valid:
            match = re.search(r'^name\s*=\s*"([^"]+)"', text, re.MULTILINE)
            if match:
                codex_names.append(match.group(1).replace("_", "-"))
        try:
            import tomllib
            tomllib.loads(text)
        except ModuleNotFoundError:
            pass
        except Exception as exc:
            check(False, f"Codex TOML syntax: {path.name} ({exc})", errors)

    def check_markdown_agents(paths: list[Path], label: str, require_subagent: bool = False) -> list[str]:
        names: list[str] = []
        for path in paths:
            try:
                meta = frontmatter(path)
                if require_subagent and meta.get("mode") != "subagent":
                    raise ValueError("mode must be subagent")
                names.append(meta["name"])
            except Exception as exc:
                check(False, f"{label} profile {path.name} ({exc})", errors)
        check(len(paths) == 9, f"9 {label} agents found ({len(paths)})", errors)
        return names

    claude_names = check_markdown_agents(claude_agents, "Claude")
    opencode_names = check_markdown_agents(opencode_agents, "OpenCode", require_subagent=True)
    check(len(codex_agents) == 9, f"9 Codex agents found ({len(codex_agents)})", errors)
    check(set(codex_names) == set(claude_names) == set(opencode_names), "Codex, Claude and OpenCode agent rosters match", errors)

    installer = ROOT / "scripts" / "install.py"
    try:
        compile(installer.read_text(encoding="utf-8"), str(installer), "exec")
        check(True, "installer Python syntax", errors)
    except Exception as exc:
        check(False, f"installer Python syntax ({exc})", errors)

    print(
        f"\nEmbedded skills: {len(embedded)} | Codex agents: {len(codex_agents)}"
        f" | Claude agents: {len(claude_agents)} | OpenCode agents: {len(opencode_agents)}"
    )
    print("Validation: " + ("PASS" if not errors else f"FAIL ({len(errors)} issue(s))"))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
