# Motion Recipes

Practical patterns, not mandatory presets. Adjust timing and behavior to the product, test on target devices, and verify current library APIs before implementation.

## 1. CSS interaction feedback

Use a small transform/opacity change for hover, focus-visible and active states. Never make hover the only feedback channel.

    .action {
      transition: transform 160ms ease, opacity 160ms ease;
    }
    .action:hover { transform: translateY(-1px); }
    .action:active { transform: translateY(0) scale(.99); }
    .action:focus-visible {
      outline: 2px solid var(--focus);
      outline-offset: 3px;
    }
    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after {
        scroll-behavior: auto !important;
        animation-duration: .01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: .01ms !important;
      }
    }

Keep reduced motion behavior aligned with the product; do not globally hide content or remove state feedback.

## 2. React state transition

For React interfaces, prefer the project's existing animation system. When adopting Motion, verify the current React package and use the official reduced-motion API. Avoid mixing multiple animation libraries for the same interaction.

Example policy: set a MotionConfig-level user preference and use useReducedMotion for exceptional large transforms/parallax. A reduced-motion branch should keep the same content and state clarity without large movement.

Official docs: https://motion.dev/docs/react-motion-config and https://motion.dev/docs/react-use-reduced-motion.

## 3. Scroll choreography

Use IntersectionObserver for simple one-time reveals. Consider GSAP ScrollTrigger only for a truly sequenced, scrubbed or pinned narrative. Do not trap native scroll or delay the content's availability.

When using GSAP, scope animations and revert them during cleanup. Use matchMedia to create responsive and reduced-motion branches rather than leaving desktop timelines active on phones.

Official docs:
- https://gsap.com/docs/v3/Plugins/ScrollTrigger/
- https://gsap.com/docs/v3/GSAP/gsap.context/
- https://gsap.com/docs/v3/GSAP/gsap.matchMedia/

## 4. Page transitions

- Preserve route semantics, browser history, focus location and loading feedback.
- Keep navigation usable when the animation is disabled.
- Avoid long full-screen blockers; prioritize the destination content.
- Ensure interrupted navigation cancels stale animation work.
- Test back/forward, direct links, slow loads and reduced motion.

## 5. Lottie and Rive

Use authored vector animations for a concise brand moment or meaningful state illustration. Check runtime size, license, renderer compatibility, state/loop controls, accessibility, and fallback. Avoid autoplay when it competes with reading or drains resources.

## 6. Three-dimensional animation

Use 3D only when object rotation, spatial relationships, simulation or inspection adds value. Use an on-demand dynamic import, static poster fallback, capped pixel ratio, pause-when-offscreen behavior, cleanup of GPU resources, keyboard/touch alternatives and reduced-motion mode. Keep the title, description and primary action in semantic HTML outside the canvas.

## Motion test matrix

| Scenario | Expected result |
|---|---|
| Default motion | Animation communicates a clear purpose |
| Reduced motion | No large travel, parallax, zoom or autoplay; content remains visible |
| Keyboard | Same state/feedback available without pointer hover |
| Touch | No hover-only instructions or inaccessible drag requirement |
| Narrow viewport | Choreography adapts or is disabled without overflow |
| Slow/failed asset | Content and actions remain available |
| Rapid repeated input | Animation retargets or cancels cleanly |
| Route change/unmount | Timelines, listeners and observers are cleaned up |
