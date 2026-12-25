# Technology Radar & Verified References

**Research snapshot: 25 December 2026**  
**Maintainer:** Human-Crafted Web Design  
**Purpose:** record significant official platform, framework, motion, 3D, agent and accessibility updates that inform the studio's implementation decisions.

This is a dated research snapshot, not a permanent recommendation or a guarantee that a version remains latest after the date above. Re-check official docs, changelogs, browser support, pricing, maintenance and licenses immediately before adoption. A technology is a candidate, not an automatic dependency.

## 1. Agent skills and orchestration

### Agent Skills — open portable package format
- Official specification: https://agentskills.io/specification
- Minimum structure: a directory with a `SKILL.md`, YAML frontmatter, and Markdown instructions.
- Supporting `scripts/`, `references/`, and `assets/` are optional.
- Names and descriptions must be concise and discovery-oriented. Use progressive disclosure: put only essential operating rules in the skill body, and load detailed references when needed.

### Codex
- Customization overview: https://learn.chatgpt.com/docs/customization/overview
- Subagents: https://learn.chatgpt.com/docs/agent-configuration/subagents
- Project-scoped custom agents use TOML under `.codex/agents/`; skills are normally stored under `.agents/skills/`.
- Skills and subagents complement project guidance, MCP tools and the lead agent. Do not put durable project facts into a procedural skill.

### Claude Code
- Skills: https://code.claude.com/docs/en/skills
- Subagents: https://code.claude.com/docs/en/sub-agents
- Skills use `SKILL.md` packages and can load supporting references when selected.
- Subagents use focused contexts and can be assigned narrower tool access and permission rules. Keep independent research/review isolated where it reduces context noise.

### OpenCode
- Agents: https://opencode.ai/docs/agents/
- Skills: https://opencode.ai/docs/skills/
- Project profiles use Markdown under `.opencode/agents/`; subagent profiles declare `mode: subagent`.
- Project skills use `.opencode/skills/<skill-id>/SKILL.md`. The directory path defines the skill ID; avoid duplicate IDs across discovered sources.
- Agent permissions are ordered; the last matching rule wins. Verify the exact current schema before relying on permission behavior.

## 2. Frontend frameworks and build systems

### React 19.3 — 9 September 2026
Official release: https://react.dev/blog/2026/09/09/react-19-3

The React team announced View Transitions and Fragment Refs as stable in React 19.3. The `<ViewTransition>` component can animate entering, exiting, moving and resizing UI as part of React transitions. The release also documents browser APIs and Trusted Types support.

**HCD guidance:** consider native React View Transitions for UI state continuity when React 19.3 is already in the stack. Do not add a motion library solely for a transition that the platform and current React version can already handle. Validate browser support and reduced-motion behavior.

### Next.js App Router — documentation surfaced v16.5.3
Official docs: https://nextjs.org/docs/app

The App Router documentation describes filesystem routing built around React's latest features, including Server Components, Suspense and Server Functions.

**HCD guidance:** inspect the actual installed Next.js version, router (App or Pages), data boundaries, and caching model before editing. Do not migrate routers just to use an example from the latest docs.

### Vite 8.0 — stable release, 12 March 2026
Official announcement: https://vite.dev/blog/announcing-vite8.html

Vite 8 adopts Rolldown as a unified Rust-based bundler and announces a searchable plugin registry at https://registry.vite.dev/.

**HCD guidance:** for Vite projects, check plugin compatibility and migration notes before upgrading. Do not claim a specific project speed-up without measuring its own build.

### Astro 6.0 — 10 March 2026
Official announcement: https://astro.build/blog/astro-6/

Astro 6 introduces a built-in Fonts API, a Content Security Policy API and Live Content Collections through its unified content layer. It also refactors the dev server around Vite's Environment API. The release identifies the Rust compiler and some rendering/cache features as experimental.

**HCD guidance:** consider Astro for content-heavy, documentation or marketing sites that benefit from server-first delivery. Mark experimental features as experimental and verify deployment adapter constraints.

### Tailwind CSS — documentation surfaced v4.3
Official compatibility docs: https://tailwindcss.com/docs/compatibility  
v4 announcement: https://tailwindcss.com/blog/tailwindcss-v4

The v4 line uses CSS-first configuration and modern CSS features. The current compatibility docs identify modern browser requirements (Chrome 111, Safari 16.4, Firefox 128 for core functionality).

**HCD guidance:** confirm the audience's browser floor before adopting v4. For older browser requirements, compare the documented fallback/older-version strategy before upgrading a project.

## 3. Motion and animation

### Motion for React
- https://motion.dev/docs/react
- https://motion.dev/docs/react-accessibility
- https://motion.dev/docs/react-use-reduced-motion

Use for component-level motion, gestures and layout transitions where a React-native API helps. Keep the reduced-motion alternative equivalent in information and functionality.

### GSAP
- https://gsap.com/docs/v3/
- https://gsap.com/docs/v3/Plugins/ScrollTrigger/
- https://gsap.com/docs/v3/GSAP/gsap.context/
- https://gsap.com/docs/v3/GSAP/gsap.matchMedia/

Use for complex timeline choreography, scrubbed sequences and responsive animation contexts. Clean up/revert timelines and listeners on component teardown and media-query changes.

### Native platform motion
- View Transitions API: https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API
- Web Animations API: https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API

Start with CSS transitions, native browser APIs or the framework's own primitives for simple state changes. Do not pull a heavyweight timeline library into a small interaction.

### Lottie and Rive
- Lottie: https://airbnb.io/lottie/
- Rive: https://rive.app/docs/

Use authored vector/stateful animation for concise brand moments or meaningful interface states. Verify runtime weight, licensing, control, fallback and accessibility.

## 4. 3D, WebGL and WebGPU

### Three.js WebGPURenderer
- Manual: https://threejs.org/manual/pages/webgpurenderer
- API: https://threejs.org/docs/

Three.js documents WebGPURenderer as a WebGPU-first universal renderer with a WebGL 2 backend fallback. Its node material system supports TSL.

**HCD guidance:** do not assume WebGPU is present on every target device. Lazy-load 3D, provide a static fallback, cap device-pixel ratio, pause off-screen animation, clean up GPU resources and keep semantic content outside the canvas.

## 5. Design systems and components

- Material Design 3: https://m3.material.io/
- Apple Human Interface Guidelines: https://developer.apple.com/design/human-interface-guidelines/
- shadcn/ui: https://ui.shadcn.com/
- Radix UI: https://www.radix-ui.com/
- React Aria: https://react-spectrum.adobe.com/react-aria/
- GOV.UK Design System: https://design-system.service.gov.uk/
- USWDS: https://designsystem.digital.gov/

Treat component libraries as behavior and implementation references, not finished visual identity. Build semantic tokens from product requirements and preserve the existing design architecture when practical.

## 6. Accessibility, performance and QA

- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- WAI-ARIA Authoring Practices: https://www.w3.org/WAI/ARIA/apg/
- MDN: https://developer.mozilla.org/
- web.dev: https://web.dev/
- Playwright: https://playwright.dev/docs/intro
- axe-core: https://github.com/dequelabs/axe-core
- Lighthouse: https://developer.chrome.com/docs/lighthouse/overview/
- PageSpeed Insights: https://pagespeed.web.dev/
- WebPageTest: https://www.webpagetest.org/

The official WCAG 2.2 recommendation covers a broad range of accessibility recommendations. Automated scans catch only a subset; combine them with keyboard, zoom/reflow, screen-reader-oriented review, reduced-motion checks and real content/localization tests.

## 7. Research protocol

For every proposed dependency:
1. Open official documentation and the relevant release notes.
2. Record the access date and version/API actually checked.
3. Verify framework and browser compatibility, license, maintenance, pricing and bundle/runtime cost.
4. Explain why the capability benefits this product.
5. Provide a no-dependency or lighter alternative where viable.
6. Re-test the implemented feature and document limitations.

Do not claim a reference was inspected if it was only discovered in a search result. Do not copy proprietary code, layouts, text or assets from reference products.
