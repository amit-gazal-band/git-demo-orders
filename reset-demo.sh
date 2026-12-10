#!/bin/sh
# Reset the demo repo (local and GitHub) to its starting state, so you can rehearse again.
# Run from inside your working copy: ./reset-demo.sh
# WARNING: force-pushes main and feature/paid-only on GitHub. Use only on the demo repo.
set -e

git merge --abort 2>/dev/null || true
git switch main
git reset --hard demo-start
git branch -f feature/paid-only paid-only-start
git branch -D fix/export-include-100 2>/dev/null || true

git push --force origin demo-start:main
git push --force origin paid-only-start:feature/paid-only
git push origin --delete fix/export-include-100 2>/dev/null || true

echo "Reset done. In teammate-copy, run: git fetch && git reset --hard origin/main"
