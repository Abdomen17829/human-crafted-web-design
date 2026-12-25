# Motion Systems and Animation Engineering

Motion should create causality, orientation, feedback, spatial continuity or expressive emphasis. It must not become a second content layer competing with the product.

## Choose the lightest tool

| Need | Start with | Escalate when |
|---|---|---|
| Hover, focus, toggles, simple reveal | CSS transitions/keyframes | Sequencing or dynamic control is genuinely complex |
| Browser-native scripted timing | Web Animations API | A shared orchestration model is needed |
| React component/state transitions | Motion for React | Advanced timeline, SVG morphing or scroll choreography is needed |
| Complex coordinated timelines / scroll | GSAP | Keep plugins scoped to demonstrated need |
| Authored vector animation | Lottie | Need a designed state machine, then evaluate Rive |
| Interactive stateful vector character/UI | Rive | Use when states and designer-authored transitions justify it |
| Spatial 3D scenes | Three.js / React Three Fiber | Use only when spatial interaction is core to the idea |

Verify APIs, framework compatibility, package names, license, maintenance and bundle impact from official current documentation before implementation. The table is a decision aid, not a declaration that every library is suitable.

## Motion grammar

Define a small, consistent vocabulary:
- **Feedback:** immediate response to user action.
- **Transition:** continuity between related interface states.
- **Entrance/exit:** reveal or dismiss content without delaying access.
- **Emphasis:** short highlight of a meaningful change.
- **Scroll choreography:** optional narrative progression; never hijack scroll.
- **Ambient motion:** rare, low-contrast, pauseable and never required to understand the interface.

Record for each significant animation: purpose, trigger, target, initial/final state, duration, easing, delay/stagger, interruption behavior, viewport conditions, reduced-motion alternative and test case.

## Timing guidance

Treat timing as a starting point, not a law:
- micro-feedback: roughly 100–180 ms;
- standard UI transition: roughly 160–260 ms;
- larger state transition: roughly 220–400 ms;
- editorial/cinematic sequence: only where justified, skippable and not blocking use.

Avoid long delays before controls become available. Use separate entrance and exit curves when it improves perceived responsiveness. Avoid large stagger counts that keep content hidden.

## Technical rules

- Prefer transform and opacity; avoid frequent animation of layout-affecting properties.
- Use transform/opacity for compositing where appropriate, but profile instead of assuming GPU acceleration is always free.
- Use IntersectionObserver for simple viewport-triggered reveals; avoid a scroll library for one reveal.
- Clean up listeners, observers, timelines and animation instances on unmount/navigation.
- Respect responsive breakpoints and input capabilities; do not depend on hover.
- Pause decorative loops when off-screen or when the page is hidden.
- Prevent layout shifts by reserving media dimensions.
- Keep interactive animations interruptible and retargetable.
- Do not autoplay sound. Do not flash or strobe.
- Keep critical content visible when animation is disabled, delayed, blocked or fails.

## Reduced motion — mandatory

Support `prefers-reduced-motion: reduce` in CSS and the chosen animation library. Replace large travel, zoom, parallax and continuous loops with immediate state changes or subtle opacity. Disable autoplay backgrounds. Never hide essential content until an animation completes. Test both normal and reduced-motion modes.

For React Motion, consult the current official docs for `MotionConfig` / `useReducedMotion`. For GSAP, check responsive setup and lifecycle cleanup in current docs. For Three.js, use animation mixers deliberately and provide a non-WebGL fallback.

## Review questions

- Does movement clarify a state or spatial relationship?
- Does the page remain fast and understandable without it?
- Can a keyboard/touch user achieve the same outcome?
- Can users interrupt or skip it?
- Does it respect the OS preference?
- Has it been checked on a low-power device and narrow viewport?
