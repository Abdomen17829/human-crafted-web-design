#!/usr/bin/env bash
set -euo pipefail
REPO="https://github.com/Abdomen17829/human-crafted-web-design.git"
BRANCH="main"

if ! command -v git >/dev/null 2>&1; then
  echo "Git is required." >&2; exit 1
fi
if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  git init
  git branch -M "$BRANCH"
  git remote add origin "$REPO"
fi
if ! git remote get-url origin >/dev/null 2>&1; then
  git remote add origin "$REPO"
fi
git add .
if git diff --cached --quiet; then
  echo "No changes to publish."
  exit 0
fi
git commit -m "${1:-chore: publish project updates}"
git push -u origin "$BRANCH"
