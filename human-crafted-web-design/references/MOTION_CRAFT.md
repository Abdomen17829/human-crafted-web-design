# Motion Craft and Interaction Quality

Motion is interaction design—not decoration. It should clarify hierarchy, state, space, causality, or feedback.

## Decision order

1. Is motion needed?
2. What does it communicate?
3. How often will it occur?
4. Which property communicates it with least layout cost?
5. Which duration/easing fit the action?
6. Can rapid repeated input interrupt or retarget it?
7. What happens under `prefers-reduced-motion`?

## Practical guidance

- Prefer transform and opacity for transitions.
- Keep common control feedback brief; long cinematic sequences should be rare and skippable.
- Use different curves for entrance, exit, and direct manipulation.
- Avoid animating width, height, top, left, or layout-heavy properties during frequent interactions.
- Keep scroll-linked effects subtle and optional; never trap scroll.
- Stop or pause decorative loops when off-screen or when they waste resources.
- Avoid auto-playing audio.
- Never require drag without keyboard/tap alternatives.
- Avoid flashing, rapid strobing, or vestibular-triggering movement.
- Essential content must remain clear when motion is disabled or never plays.

## Reduced motion

When `prefers-reduced-motion: reduce` is active:
- remove parallax, large travel, zoom, and auto-moving backgrounds;
- reduce or remove nonessential transitions;
- preserve useful state feedback through immediate color, border, or opacity changes;
- do not hide content or break layout.

## Review findings

Flag motion that:
- exists only because a page feels empty;
- repeats the same fade-up on every section;
- delays common controls;
- cannot be interrupted;
- depends on hover for essential feedback;
- animates layout properties under repeated input;
- competes with reading or essential actions;
- has no reduced-motion behavior.

The cleanest animation is often no animation. Use it only when the user benefits.
