# Human-Crafted Web Design

**An agentic design and frontend studio for AI coding agents.**  
[Official website](https://abdomen17829.github.io/human-crafted-web-design/) · [GitHub repository](https://github.com/Abdomen17829/human-crafted-web-design)  
Product strategy · Art direction · UX architecture · Design systems · Motion · 3D · Frontend · Accessibility · QA

[![Quality audit](https://github.com/Abdomen17829/human-crafted-web-design/actions/workflows/quality.yml/badge.svg)](https://github.com/Abdomen17829/human-crafted-web-design/actions/workflows/quality.yml)
[![Stars](https://img.shields.io/github/stars/Abdomen17829/human-crafted-web-design?style=social)](https://github.com/Abdomen17829/human-crafted-web-design/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> Design with a point of view. Build with specialists. Ship with proof.

Human-Crafted Web Design 3.1 is no longer a single prompt. It is an **agent-orchestrated design and engineering system** that turns a product brief into researched art direction, usable UX, a coherent design system, purposeful motion, real frontend implementation, and evidence-based QA.

It does not disguise AI authorship or game AI detectors. It addresses the causes of generic interfaces: weak product understanding, unexamined defaults, repetitive composition, placeholder content, decorative animation, inaccessible controls, and untested behavior.

## What makes v3.1 different?

- **Creative Technical Director:** a lead orchestrator that plans the workflow, delegates bounded work, resolves conflicts, integrates output, and owns the final quality gate.
- **9 specialist agents:** Product Strategist, Reference Researcher, Art Director, UX Architect, Motion Designer, Frontend Engineer, Creative Developer, Accessibility Auditor, and QA Engineer.
- **12 embedded skills:** task-specific workflows that can be loaded independently instead of stuffing every instruction into one giant prompt.
- **Native agent profiles:** Codex custom agents (TOML), Claude Code subagents (Markdown), and native OpenCode subagents/skills, with portable role briefs for other compatible clients.
- **Research and reference system:** source evaluation, current official documentation checks, design systems, frontend patterns, motion libraries, and asset provenance.
- **Official studio website:** bilingual English/Arabic landing page, searchable reference library, agent directory, skill catalog, installation guide, project showcase, sitemap and social preview.
- **Motion and creative development:** CSS/Web Animations, Motion, GSAP, Lottie/Rive, SVG, Three.js and React Three Fiber selection guidance—with reduced-motion and fallback requirements.
- **Quality and evidence:** a weighted 100-point quality gate, hard-stop defects, a dependency-free static HTML audit, and a browser QA protocol.
- **Five showcase projects:** independent concepts with different product contexts and visual languages.

## Install

### Recommended: install the main skill

Requires Node.js 22.20 or later for the skills CLI.

    npx skills add Abdomen17829/human-crafted-web-design --skill human-crafted-web-design

After the skills CLI installs the main skill, run the bundled installer from the installed directory to export all 12 sibling skills and native profiles. For Codex: python .agents/skills/human-crafted-web-design/scripts/install.py --target . --platform codex. For Claude Code: python .claude/skills/human-crafted-web-design/scripts/install.py --target . --platform claude. For OpenCode: python .opencode/skills/human-crafted-web-design/scripts/install.py --target . --platform opencode.

### Install the full studio pack and native agents

Clone or download this repository, then run from its root:

    python human-crafted-web-design/scripts/install.py --target . --platform all

This exports the main skill and 12 sibling skills into .agents/skills/ (Codex), .claude/skills/ (Claude Code), and .opencode/skills/ (OpenCode). It also installs 9 native agents into .codex/agents/, .claude/agents/, and .opencode/agents/.

Existing files are preserved by default. Add --force only when intentionally replacing existing copies. Reload your coding agent after installation.

Install only one native agent set:

    python human-crafted-web-design/scripts/install.py --target . --platform codex
    python human-crafted-web-design/scripts/install.py --target . --platform claude
    python human-crafted-web-design/scripts/install.py --target . --platform opencode

Use --platform both for Codex + Claude Code, or --platform all for all three platforms. OpenCode reads Markdown subagents from .opencode/agents/ and skills from .opencode/skills/. No model is hard-coded in its profiles, so subagents inherit the parent session model. See the [official OpenCode agent](https://opencode.ai/docs/agents) and [skill](https://opencode.ai/docs/skills) docs.

The main skill also works without native subagents: clients without delegation support use its sequential specialist workflow. No model or provider is hard-coded; each agent inherits the host configuration.

## The 12 embedded skills

| Skill | Focus |
|---|---|
| product-discovery | Product brief, audience, jobs, constraints, success criteria |
| reference-research | Current design research and official API/license verification |
| art-direction | Visual concepts, composition, type, color, imagery |
| ux-architecture | Information architecture, journeys, forms, states |
| design-systems | Semantic tokens, reusable components, responsive rules |
| motion-animation | Motion systems, microinteractions, scroll, reduced motion |
| creative-development-3d | SVG, Canvas, WebGL, Three.js, interactive visuals |
| frontend-engineering | HTML, CSS, React, Next.js and implementation |
| content-and-assets | Product copy, media, fonts, icons, licenses and provenance |
| accessibility-localization | WCAG-informed checks, keyboard, RTL and localization |
| performance-optimization | Rendering, assets, JS budgets and Core Web Vitals |
| browser-qa-review | Responsive, functional, visual and regression QA |

## The specialist studio

| Agent | Responsibility |
|---|---|
| Product Strategist | Understand the business, audience, user jobs and constraints |
| Reference Researcher | Research live examples and verify current technical sources |
| Art Director | Create distinctive visual directions and critique visual quality |
| UX Architect | Define navigation, flows, content structure and interface states |
| Motion Designer | Design motion language, animation choreography and fallbacks |
| Frontend Engineer | Implement the agreed system in the existing stack |
| Creative Developer | Build bespoke SVG, Canvas, WebGL and 3D experiences |
| Accessibility Auditor | Audit semantics, keyboard, focus, motion, contrast and RTL |
| QA Engineer | Test real routes, responsive states, behavior, console and performance |

Specialists are spawned only when useful. Research and review can run in parallel; implementation ownership stays coordinated to prevent conflicting edits. When a host cannot spawn agents, the lead performs the roles sequentially without pretending that separate agents ran.

## Workflow

1. Reconnaissance and project constraints
2. Product and content brief
3. Focused reference research
4. Two or three art-direction options and a reasoned choice
5. UX architecture and state model
6. Semantic design tokens and component contracts
7. Motion system and custom visual/3D decisions
8. Frontend implementation
9. Independent design, accessibility and browser review
10. Quality gate and documented handoff

## Showcase

![Five project previews: FORM / 01, ARCA, STRATA, CIRCA, and KŌRA](docs/assets/showcase-preview.svg)

| Project | Direction | Demonstrates |
|---|---|---|
| [ARCA](showcase/sites/arca/) | Architecture / editorial | Restrained typography, spatial composition, warm materials |
| [MIZAN](showcase/sites/mizan/) | Arabic commerce / RTL | Arabic-first hierarchy, filtering, cart interactions |
| [STRATA](showcase/sites/strata/) | SaaS / analytics | Dense information, data visualization, dashboard patterns |
| [CIRCA](showcase/sites/circa/) | Culture / experimental | Expressive typography, event discovery, ticket-form prototype |
| [KŌRA](showcase/sites/kora/) | Product / industrial | Product storytelling and interactive CSS 3D-style object |

Open the [showcase index](showcase/index.html) locally, or publish the showcase directory with [GitHub Pages](docs/GITHUB_SETUP.md). The expected live URL is [abdomen17829.github.io/human-crafted-web-design](https://abdomen17829.github.io/human-crafted-web-design/) once Pages is enabled.

## Quality tools

Run the static HTML audit (Python 3.10+, no third-party packages):

    python human-crafted-web-design/scripts/quality_audit.py showcase
    python human-crafted-web-design/scripts/quality_audit.py showcase --json

Run the skill and agent pack validator:

    python human-crafted-web-design/scripts/validate_skill_pack.py

The static audit is a fast source check—not a replacement for browser, keyboard, screen-reader, performance, and human usability testing.

## Documentation

- [Agent orchestration playbook](human-crafted-web-design/references/AGENT_ORCHESTRATION.md)
- [Reference research protocol](human-crafted-web-design/references/REFERENCE_RESEARCH.md)
- [Art direction](human-crafted-web-design/references/ART_DIRECTION.md)
- [UX patterns](human-crafted-web-design/references/UX_PATTERNS.md)
- [Design systems](human-crafted-web-design/references/DESIGN_SYSTEMS.md)
- [Motion craft](human-crafted-web-design/references/MOTION_CRAFT.md)
- [Motion systems](human-crafted-web-design/references/MOTION_SYSTEMS.md)
- [Motion recipes](human-crafted-web-design/references/MOTION_RECIPES.md)
- [Asset pipeline and provenance](human-crafted-web-design/references/ASSET_PIPELINE.md)
- [Frontend engineering](human-crafted-web-design/references/FRONTEND_ENGINEERING.md)
- [Quality gate](human-crafted-web-design/references/QUALITY_GATE.md)
- [Resource catalog](human-crafted-web-design/references/RESOURCE_CATALOG.md)
- [Technology radar](human-crafted-web-design/references/TECHNOLOGY_RADAR.md)
- [Research basis](human-crafted-web-design/references/RESEARCH_BASIS.md)

## Principles

1. Make visual decisions specific to the product.
2. Borrow principles from references, not their surface styling or proprietary assets.
3. Write useful, truthful content before decorating the interface.
4. Every visible control must have a meaningful outcome.
5. Treat accessibility, responsiveness and performance as part of design.
6. Motion must communicate something and respect reduced-motion preferences.
7. Keep specialist outputs evidence-backed and the lead accountable.
8. State what was tested—and what was not.

## Official website

The public website is published from the website/ directory. It includes the studio overview, specialist agent directory, twelve-skill catalog, dated technology/reference library, installation guide, Arabic homepage and the original demos under /showcase/. See [website documentation](docs/WEBSITE.md).

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Design contributions should include product context, rationale, responsive behavior, accessibility, and validation evidence.

## License

MIT. See [LICENSE](LICENSE).

If the workflow or examples are useful, consider starring the repository and sharing it with developers who build with AI coding agents.

---

**Built by [Abdo](https://github.com/Abdomen17829).**
