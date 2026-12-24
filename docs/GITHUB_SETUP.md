# GitHub setup

## Enable the showcase site

The repository includes a GitHub Actions workflow at `.github/workflows/pages.yml`.

1. Open **Settings → Pages** in the repository.
2. Under **Build and deployment**, choose **GitHub Actions** as the source.
3. Open **Actions** and run **Deploy showcase to GitHub Pages**, or push a change under `showcase/`.
4. Wait for the workflow to finish successfully.

The expected public URL is:

`https://abdomen17829.github.io/human-crafted-web-design/`

The workflow publishes only the `showcase/` directory. The skill source and repository documentation remain in the repository, not in the Pages artifact.

## Quality checks

Every push to `main` and every pull request runs the static HTML quality audit. The audit is a useful baseline, not a substitute for browser, assistive-technology, or performance testing.

## Repository presentation

GitHub's social preview image can be set under **Settings → General → Social preview** using `docs/assets/social-preview.png`.
