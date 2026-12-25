# Research Basis

**Research snapshot:** 25 December 2026.  
**Purpose:** document the public principles that informed this skill. This is a curated synthesis, not a claim to have exhaustively reviewed every skill or resource on the internet.

## Design and usability foundations

- [Nielsen Norman Group](https://www.nngroup.com/articles/): usability research, interaction patterns, information architecture, and visual hierarchy.
- [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/): normative accessibility success criteria.
- [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/): interaction patterns for accessible widgets; use native HTML first.
- [Material Design 3](https://m3.material.io/): design-system foundations, components, and motion.
- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/): platform behavior and interface conventions.
- [USWDS](https://designsystem.digital.gov/): accessible, reusable government interface patterns.
- [GOV.UK Design System](https://design-system.service.gov.uk/): content-first services and tested components.

## Frontend engineering and performance

- [web.dev](https://web.dev/): web platform guidance, Core Web Vitals, images, performance, and accessibility.
- [web.dev Learn Accessibility](https://web.dev/learn/accessibility/): practical accessibility guidance.
- [React documentation](https://react.dev/learn): current React mental model and APIs.
- [Next.js documentation](https://nextjs.org/docs): routing, rendering, data, caching, and deployment.
- [MDN Web Docs](https://developer.mozilla.org/): HTML, CSS, JavaScript, browser APIs, and compatibility.
- [Vercel Web Interface Guidelines](https://vercel.com/design/guidelines): pragmatic interface implementation checks.

## Agent skill and design workflow references

- [Anthropic Skills repository](https://github.com/anthropics/skills): examples of modular, task-oriented agent skills.
- [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills): frontend and React-oriented agent workflows.
- [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill): design system generation and pattern guidance.
- [Emil Kowalski's animation principles](https://emilkowal.ski/): interaction and motion craft.
- [Taste skill](https://github.com/Leonxlnx/taste-skill): a reference point for art direction and avoiding generic interfaces.

These projects were used as public inspiration for workflow structure and topic coverage. This repository independently synthesizes principles and does not copy their skill text or claim affiliation.

## Motion and 3D

- [Motion](https://motion.dev/docs): React/browser animation APIs.
- [GSAP](https://gsap.com/docs/v3/): timeline-based animation.
- [Rive](https://rive.app/docs/): interactive stateful graphics.
- [Lottie](https://airbnb.io/lottie/): playback of authored vector animation.
- [Three.js](https://threejs.org/docs/): browser 3D graphics.
- [React Three Fiber](https://r3f.docs.pmnd.rs/): declarative React renderer for Three.js.
- [Spline](https://docs.spline.design/): interactive 3D design and embedding.

## Research method

1. Start from the project category, audience, and task.
2. Inspect a small set of live references, not a huge unreviewed image dump.
3. Prefer official documentation for APIs, browser support, pricing, and license.
4. Record date checked and what was actually observed.
5. Re-check status before depending on any external library or resource.

## Important limitations

- Web design is subjective and context-dependent. A pattern is not an anti-pattern in every context.
- No visual style reliably proves AI authorship.
- Search engine rankings and online directories are not quality certifications.
- Tool pricing, availability, APIs, and licenses can change. Verify at the point of use.
- Automated static audits and browser checks cannot fully replace human usability and accessibility review.

## Agent orchestration standards (checked 25 December 2026)

- [Agent Skills specification](https://agentskills.io/specification): interoperable skill folders with required YAML frontmatter and optional scripts, references, and assets.
- [Agent Skills reference implementation and documentation](https://github.com/agentskills/agentskills): public standard and examples.
- [Codex customization overview](https://learn.chatgpt.com/docs/customization/overview): how project guidance, skills, MCP and subagents complement each other.
- [Codex custom subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents): project-scoped TOML profiles, role requirements and delegation guidance.
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents): isolated specialist contexts, profile metadata, tool inheritance and invocation behavior.
- [Claude Code skills](https://code.claude.com/docs/en/skills): skill metadata, reusable instructions, and invocation behavior.

## Motion implementation sources (checked 25 December 2026)

- [Motion accessibility](https://motion.dev/docs/react-accessibility): reduced-motion policies for React motion components.
- [Motion useReducedMotion](https://motion.dev/docs/react-use-reduced-motion): adapting or disabling motion based on user preference.
- [GSAP matchMedia](https://gsap.com/docs/v3/GSAP/gsap.matchMedia/): responsive animation setup and automatic reversion when a media query stops matching.
- [GSAP context](https://gsap.com/docs/v3/GSAP/gsap.context/): scoped animations and cleanup/reversion.
- [GSAP ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/): scroll-based sequencing and interaction.
- [Three.js AnimationMixer](https://threejs.org/docs/pages/AnimationMixer.html): playback and control of object animations.

These sources document capability and implementation behavior; they do not imply every dependency should be added to a project. Verify current versions, license, browser support, and performance before adoption.

## OpenCode agent and skill integration (checked 25 December 2026)

- [OpenCode Agents](https://opencode.ai/docs/agents): native Markdown subagents in `.opencode/agents/`, frontmatter metadata, child-session behavior, permissions, and model inheritance.
- [OpenCode Skills](https://opencode.ai/docs/skills): discoverable `SKILL.md` directories, native project/global discovery paths, skill IDs, permission controls, and supporting-file loading.

The OpenCode profiles in this repository use its documented Markdown frontmatter and `mode: subagent`. They deliberately omit a model field so the active parent session model is inherited. Read-only specialist profiles deny edit actions; QA retains the ability to run permitted tests while remaining unable to edit files.

## Current web platform and framework snapshot (checked 25 December 2026)

- [React 19.3 release](https://react.dev/blog/2026/09/09/react-19-3) — View Transitions and Fragment Refs became stable.
- [Next.js App Router](https://nextjs.org/docs/app) — official docs surfaced App Router v16.5.3; includes Server Components, Suspense and Server Functions.
- [Vite 8 announcement](https://vite.dev/blog/announcing-vite8.html) — stable Vite 8 adopts Rolldown as a unified Rust-based bundler.
- [Astro 6 announcement](https://astro.build/blog/astro-6/) — Fonts API, CSP API and Live Content Collections; some Rust compiler and rendering features remain experimental.
- [Tailwind CSS compatibility](https://tailwindcss.com/docs/compatibility) — docs surfaced v4.3; core v4 browser floor is Chrome 111, Safari 16.4 and Firefox 128.
- [Three.js WebGPURenderer](https://threejs.org/manual/pages/webgpurenderer) — WebGPU renderer with a WebGL 2 fallback.
- [MDN View Transitions API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API) — native API reference.

For full descriptions, adoption caveats and official links, see `TECHNOLOGY_RADAR.md`. Current versions are date-stamped snapshots and must be checked again before project adoption.
