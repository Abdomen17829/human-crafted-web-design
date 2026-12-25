# Specialist agent profiles

This bundle includes three native agent formats:

- `codex/*.toml` — project-scoped Codex custom subagents.
- `claude/*.md` — Claude Code subagents.
- `opencode/*.md` — OpenCode Markdown subagents using `mode: subagent`.
- `../references/AGENT_ORCHESTRATION.md` — portable role contracts for clients without native subagents.

Install the full pack into the current project:

```bash
python scripts/install.py --target . --platform all
```

Platform targets:
- Codex: skills in `.agents/skills/`, agents in `.codex/agents/`.
- Claude Code: skills in `.claude/skills/`, agents in `.claude/agents/`.
- OpenCode: skills in `.opencode/skills/`, agents in `.opencode/agents/`.

The installer also exports the 12 nested skills as separate, discoverable skill directories for each client.

OpenCode agent files use its documented Markdown frontmatter and inherit the parent session model because no model is hard-coded. Read-only specialists deny edit access; execution-oriented specialists retain only the permissions needed for their defined task. See https://opencode.ai/docs/agents and https://opencode.ai/docs/skills.

Existing files are preserved by default. Use `--force` only when intentionally replacing them. Reload the coding agent after installation. No model/provider is hard-coded; each agent uses the host configuration unless the user configures otherwise.

Native subagents are optional: the main skill remains usable sequentially on clients without subagent support.
