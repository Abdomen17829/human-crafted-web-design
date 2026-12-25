# Design System Engineering

## Start with semantic roles

Define tokens around meaning, not one-off hex values:
- Color: canvas, surface, elevated, text, muted, border, brand, interactive, focus, success, warning, danger.
- Type: display, heading, body, label, numeric, code; include script coverage and fallback stacks.
- Layout: content max-width, grid columns, gutters, spacing scale, breakpoints/container thresholds.
- Shape: radius tiers, border widths, elevation and surface treatments.
- Motion: duration tiers, easing curves, distance, stagger limits, reduced-motion policy.
- Media: aspect ratios, focal-point rules, crop modes, loading placeholders.

## Token quality

- Each token has one clear purpose and documented contrast pair where relevant.
- Avoid arbitrary component-level color overrides.
- Prefer CSS custom properties as the source of truth where appropriate.
- Keep spacing and type scales coherent, but allow intentional editorial exceptions.
- Use logical CSS properties so the system localizes to RTL.
- Test long text, localization, zoom and content growth before freezing the system.

## Components

Create reusable components when they encode repeated behavior or stable visual rules—not merely because two sections both have a border. Define:
- variants with meaningful semantic names;
- props/API and default behavior;
- keyboard and focus behavior;
- loading, empty, error, disabled and success states;
- responsive behavior;
- content constraints;
- motion/reduced-motion behavior;
- tests or stories when the project has that infrastructure.

## Documentation and governance

Document token intent and examples. Keep a small set of source-of-truth tokens. Do not build an elaborate design-system package for a one-page site unless the user needs it. Avoid breaking existing conventions without a migration reason.

## Review

Ask whether a component is genuinely reusable, whether a token has semantic meaning, whether variants are understandable, and whether the system improves consistency without flattening unique content.
