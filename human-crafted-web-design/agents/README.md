# Specialist agent profiles

This bundle includes:
- `codex/*.toml` — project-scoped Codex custom subagents.
- `claude/*.md` — Claude Code subagents.
- `../references/AGENT_ORCHESTRATION.md` — portable role contracts for clients without native subagents.

Run the installer from the installed skill directory (or from the repository's skill folder) to export the selected profiles into the current project:

```bash
python scripts/install.py --target . --platform both
```

Agents inherit the host session's model/provider/tool permissions unless the host's own configuration says otherwise. No model is hard-coded. Native subagents are optional: the main skill still works sequentially on clients without delegation support.
