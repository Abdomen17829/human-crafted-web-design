---
name: motion-animation
description: Plan and implement accessible motion systems, microinteractions, page transitions, scroll choreography, SVG motion and 3D animation.
---
# Motion Animation

1. State the purpose of every animation: feedback, state, spatial continuity, hierarchy or narrative.
2. Specify trigger, target, properties, timing, easing, interruption, responsive behavior and tests.
3. Use the lightest technique: CSS, Web Animations API, Motion, GSAP, Lottie/Rive or Three.js as justified.
4. Verify current official docs, browser/framework support, licensing and bundle cost.
5. Prefer transform/opacity; clean up observers, listeners, timelines and animation instances.
6. Support `prefers-reduced-motion`: remove large travel, parallax, zoom and autoplay loops; preserve immediate feedback and content.
7. Avoid scroll trapping, flashing, auto-playing sound, hover-only behavior, long blocking sequences and hidden essential content.
8. Test normal and reduced-motion modes on narrow and low-power devices.