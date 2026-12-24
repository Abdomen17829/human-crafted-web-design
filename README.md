# Human-Crafted Web Design

**A design-and-engineering skill for AI coding agents.**  
Art direction · UX systems · Motion craft · Frontend engineering · Browser QA

[![Quality audit](https://github.com/Abdomen17829/human-crafted-web-design/actions/workflows/quality.yml/badge.svg)](https://github.com/Abdomen17829/human-crafted-web-design/actions/workflows/quality.yml)
[![Stars](https://img.shields.io/github/stars/Abdomen17829/human-crafted-web-design?style=social)](https://github.com/Abdomen17829/human-crafted-web-design/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> Design with a point of view. Ship with proof.

Human-Crafted Web Design turns a product brief into a coherent visual direction, a usable interface system, a thoughtful implementation, and a verifiable handoff.

It does **not** try to hide AI authorship or game AI detectors. It addresses the causes of generic-looking interfaces: weak product understanding, unexamined defaults, repetitive composition, placeholder copy, decorative motion, and untested controls.

## Workflow

1. Reconnaissance and product understanding
2. Product, content, and audience brief
3. Focused reference research
4. Art-direction options and a reasoned choice
5. Design system and UX architecture
6. Implementation and purposeful motion
7. Browser, responsive, accessibility, and interaction QA
8. Quality gate and documented handoff

## What's included

- **Art direction:** visual directions grounded in the product, audience, content, and constraints.
- **UX patterns:** layouts and interaction models selected by user task—not trend.
- **Motion craft:** purposeful motion with performance and reduced-motion behavior.
- **Frontend engineering:** practical guidance for semantic HTML, CSS, React, Next.js, assets, and performance.
- **Quality gate:** weighted 100-point review plus critical blockers.
- **Research library:** curated resources for design inspiration, UI systems, motion, 3D, graphics, icons, typography, and tooling.
- **Static audit script:** dependency-free Python checks for common HTML, link, label, and accessibility issues.
- **Showcase:** five independent website concepts with different visual languages.

## Showcase

![Five project previews: FORM / 01, ARCA, STRATA, CIRCA, and KŌRA](docs/assets/showcase-preview.svg)

| Project | Direction | Demonstrates |
|---|---|---|
| [ARCA](showcase/sites/arca/) | Architecture / editorial | Restrained typography, spatial composition, warm materials |
| [MIZAN](showcase/sites/mizan/) | Arabic commerce / RTL | Arabic-first hierarchy, filtering, cart interactions |
| [STRATA](showcase/sites/strata/) | SaaS / analytics | Dense information, data visualization, dashboard patterns |
| [CIRCA](showcase/sites/circa/) | Culture / experimental | Expressive typography, event discovery, ticket-form prototype |
| [KŌRA](showcase/sites/kora/) | Product / industrial | Product storytelling and interactive CSS 3D-style object |

Open the [showcase index](showcase/index.html) locally, or publish the `showcase/` directory with [GitHub Pages](docs/GITHUB_SETUP.md). The expected live URL is [abdomen17829.github.io/human-crafted-web-design](https://abdomen17829.github.io/human-crafted-web-design/) once Pages is enabled.

## Install

Copy the full `human-crafted-web-design/` directory into your coding agent's skills directory.

Common project-level locations:

```text
.agents/skills/human-crafted-web-design/
.claude/skills/human-crafted-web-design/
```

Keep the complete directory structure. The main `SKILL.md` loads supporting references and scripts as needed.

Example prompt:

> Use the human-crafted-web-design skill. Inspect this project, write a concise design brief, compare two visual directions, implement the chosen direction, then run the quality audit and browser checks.

## Run the quality audit

Requires Python 3.10+ and no third-party packages.

```bash
python human-crafted-web-design/scripts/quality_audit.py showcase
python human-crafted-web-design/scripts/quality_audit.py showcase --json
```

This is a fast static check—not a replacement for browser, keyboard, screen-reader, or performance testing.

## Run the showcase locally

```bash
python -m http.server 8000
```

Open <http://localhost:8000/showcase/>.

## Project structure

```text
.
├── human-crafted-web-design/
│   ├── SKILL.md
│   ├── references/
│   ├── scripts/
│   └── templates/
├── showcase/
│   ├── index.html
│   └── sites/{arca,mizan,strata,circa,kora}/
├── qa/
├── docs/assets/
└── .github/workflows/
```

## Principles

1. Make visual decisions specific to the product.
2. Borrow principles from references, not surface styling.
3. Prefer useful content over decorative filler.
4. Every visible control should have a meaningful outcome.
5. Accessibility, responsive behavior, and performance are part of design.
6. State what was tested—and what was not.

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Design contributions should include product context, reasoning, responsive behavior, and validation evidence.

## License

MIT. See [LICENSE](LICENSE).

## Sources

Research notes link to public skills, design systems, and official documentation that informed this workflow. This project synthesizes general practices; it does not copy third-party skill files or claim affiliation with referenced authors. See `human-crafted-web-design/references/RESEARCH_BASIS.md` and `RESOURCE_CATALOG.md`.

If the workflow or examples are useful, please consider starring the repository. Genuine stars from people who find the project useful help others discover it.

---

**Built by [Abdo](https://github.com/Abdomen17829).**
