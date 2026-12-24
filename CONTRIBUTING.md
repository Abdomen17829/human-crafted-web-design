# Contributing

Thanks for helping improve Human-Crafted Web Design.

## Before opening an issue

- Search existing issues to avoid duplicates.
- Include the skill version, coding agent, framework, and a minimal reproduction when relevant.
- For design feedback, explain the product, audience, user task, and what feels wrong.

## Pull requests

1. Keep changes focused and explain the user-facing impact.
2. Preserve the modular skill structure; do not collapse references into one huge prompt.
3. Add or update references when behavior changes.
4. Run the static audit:

   ```bash
   python human-crafted-web-design/scripts/quality_audit.py showcase
   ```

5. For showcase changes, test desktop and mobile, keyboard behavior, all visible controls, and reduced motion.
6. Update the QA report honestly. Do not claim tests that were not run.

## Design contributions

A useful design contribution includes:
- A short product and audience brief.
- The visual direction and rationale.
- Responsive states.
- Interaction behavior.
- Accessibility considerations.
- Screenshots or a short recording of the result.

## Code style

Prefer semantic HTML, readable CSS, progressive enhancement, minimal dependencies, and clear naming. Avoid introducing a library for a one-line effect.

By contributing, you agree that your contributions are provided under the repository's MIT license.
