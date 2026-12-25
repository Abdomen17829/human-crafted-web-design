# Contributing

Thanks for helping improve Human-Crafted Web Design.

## Before opening an issue

- Search existing issues to avoid duplicates.
- Include the skill version, coding agent/client, framework, and a minimal reproduction when relevant.
- For design feedback, explain the product, audience, user task, and what feels wrong.
- For research/resource suggestions, include the canonical URL, the date checked, and what you personally verified.

## Pull requests

1. Keep changes focused and explain the user-facing impact.
2. Preserve the modular skill structure; do not collapse references into one oversized prompt.
3. Update the main orchestrator whenever a new skill, reference, agent, script, or template changes the workflow.
4. When adding an embedded skill, use a dedicated folder with its own valid SKILL.md frontmatter (name and description).
5. When adding or renaming a specialist, keep Codex TOML, Claude Code Markdown, and OpenCode Markdown profiles aligned. Update the portable contract in references/AGENT_ORCHESTRATION.md.
6. Verify any framework/API behavior from official current docs. Record date and source.
7. Run the pack validator and showcase audit:

       python human-crafted-web-design/scripts/validate_skill_pack.py
       python human-crafted-web-design/scripts/quality_audit.py showcase

8. Smoke-test all native installation targets:

       python human-crafted-web-design/scripts/install.py --target /tmp/hcd-install-test --platform all

   Confirm the main skill, embedded sibling skills, Codex agents, Claude Code agents, and OpenCode agents are present in the target.
9. For showcase changes, test desktop and mobile, keyboard behavior, all visible controls, and reduced motion.
10. Update the QA report honestly. Do not claim tests that were not run.

## Agent profile standards

- Keep agents narrow, with one clearly described responsibility and an explicit handoff.
- Do not hard-code a model/provider unless there is a documented compatibility reason.
- Prefer read-only permissions for research, audit, and QA roles when the host supports them.
- Avoid overlapping write ownership; document file ownership for parallel implementation.
- Keep the sequential fallback usable for clients without subagents.
- Never claim an agent, browser, accessibility scan, or performance measurement ran unless it actually did.

## Design contributions

A useful design contribution includes:
- A short product and audience brief.
- The visual direction and rationale.
- Responsive states.
- Interaction behavior and state coverage.
- Accessibility and reduced-motion considerations.
- Screenshots or a short recording of the result.
- Asset sources and license/attribution details.

## Code style

Prefer semantic HTML, readable CSS, progressive enhancement, minimal dependencies, clear naming, and documented fallbacks. Avoid introducing a library for a one-line effect. Preserve accessibility and performance as part of visual quality.

By contributing, you agree that your contributions are provided under the repository's MIT license.
