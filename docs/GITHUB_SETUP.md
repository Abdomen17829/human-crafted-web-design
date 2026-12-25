# GitHub Pages setup

## Official website

The repository now publishes the complete public website from the website/ directory using .github/workflows/pages.yml.

Expected public URL:

https://abdomen17829.github.io/human-crafted-web-design/

The deployed site includes:
- Main studio homepage (English).
- Arabic homepage at /ar/.
- Specialist agent directory at /agents/.
- Embedded skill catalog at /skills/.
- Searchable references and technology radar at /reference/.
- Multi-platform installation guide at /install/.
- Original five-project showcase preserved at /showcase/.

## Deployment requirements

1. Open Settings → Pages in the repository.
2. Under Build and deployment, choose GitHub Actions as the source.
3. Push a change under website/** or showcase/**, or manually run Deploy official website to GitHub Pages from Actions.
4. Check the workflow's build and deployment jobs. The workflow copies the existing showcase/ directory into website/showcase/ before uploading the Pages artifact.
5. After a successful deploy, open the expected public URL above.

The workflow calls actions/configure-pages with enablement enabled, but the repository's Pages setting and permissions must still allow GitHub Actions deployment. A successful upload step alone is not proof that the public URL is live.

## Quality checks

Every push to main and every pull request runs:
- Agent/skill bundle validation.
- Full installer smoke test for Codex, Claude Code and OpenCode.
- Static HTML audit for the original showcase.
- Static HTML audit for the official website, including the copied showcase.

These static checks are a baseline, not a replacement for manual browser, keyboard, screen-reader or performance testing.

## Updating references

The technology page is a date-stamped snapshot, not an evergreen guarantee. When adding a version or API:
1. Check official release notes and docs.
2. Record the exact research date and what was confirmed.
3. Include browser/framework support, license, maintenance, pricing and caveats.
4. Update TECHNOLOGY_RADAR.md, RESOURCE_CATALOG.md, and RESEARCH_BASIS.md as appropriate.
5. Keep the website reference cards aligned with repository documentation.
