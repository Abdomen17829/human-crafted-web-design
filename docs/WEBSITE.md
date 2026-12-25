# Official website documentation

## Structure

The public site is a dependency-free static website in website/ and is deployed to GitHub Pages.

- index.html — English studio homepage and overview.
- ar/index.html — Arabic/RTL localized homepage.
- agents/index.html — nine specialist roles, responsibilities and profile links.
- skills/index.html — twelve embedded Agent Skills with source links.
- reference/index.html — searchable and filterable official technology/design reference library.
- install/index.html — platform-specific and all-platform installation guide.
- showcase/ — populated during deployment by copying the original showcase/ folder.
- assets/site.css — shared design system and responsive layout.
- assets/site.js — mobile navigation, copy controls, progressive reveal, reference filtering and install tabs.
- assets/favicon.svg and assets/social-preview.svg — brand assets.
- 404.html, robots.txt and sitemap.xml — site discovery and error handling.

The website uses static HTML, CSS and minimal vanilla JavaScript to keep the GitHub Pages build simple, fast and dependency-free. It does not ship a frontend framework or animation dependency merely for the marketing site.

## Local preview

From the repository root:

    cp -R showcase website/showcase
    python -m http.server 8000 --directory website

Open http://localhost:8000/.

Do not run the copy command repeatedly without removing or refreshing website/showcase first; the deployment workflow starts from a clean checkout and performs the copy once.

## Design and accessibility

The site uses a shared set of semantic design tokens in site.css, a responsive layout, keyboard-visible focus, a collapsible mobile nav, and a reduced-motion mode. Interactive controls use native buttons and links. The motion in the hero illustration is decorative and must not be required to understand the agent architecture.

## Updating the content

- Update the agent list in agents/index.html when agent responsibilities or profiles change.
- Update the skill cards in skills/index.html when embedded skills change.
- Update the reference cards in reference/index.html and the underlying TECHNOLOGY_RADAR.md, RESOURCE_CATALOG.md and RESEARCH_BASIS.md together.
- Keep the snapshot date accurate. Version numbers are observed from official documentation and may change after the snapshot.
- Update the install page when platform paths or installer flags change.
- Keep README.md, README_AR.md and CHANGELOG.md aligned with public changes.

## Deployment

The Pages workflow uploads website/ as the artifact after copying showcase/ into website/showcase/. It runs on pushes to website/**, showcase/** and its workflow file, or can be started manually from GitHub Actions.

The official public URL is:

https://abdomen17829.github.io/human-crafted-web-design/
