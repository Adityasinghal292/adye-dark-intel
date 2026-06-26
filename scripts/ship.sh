#!/usr/bin/env bash
# One-shot deploy helper. Run this from your Mac terminal.
# Prereqs: git, gh (GitHub CLI, run `gh auth login` once).
set -euo pipefail

REPO_NAME="${REPO_NAME:-adye-dark-intel}"
VISIBILITY="${VISIBILITY:-public}"

cd "$(dirname "$0")/.."

if ! command -v gh >/dev/null; then
  echo "error: GitHub CLI 'gh' not installed. Install: brew install gh && gh auth login" >&2
  exit 1
fi

if [ ! -d .git ]; then
  git init -q
  git add -A
  git -c user.email=you@local -c user.name=you commit -q -m "initial commit: ADYE Dark Intel"
fi

if ! gh repo view "$REPO_NAME" >/dev/null 2>&1; then
  echo "creating GitHub repo: $REPO_NAME"
  gh repo create "$REPO_NAME" --"$VISIBILITY" --source=. --push
else
  echo "repo exists; pushing latest"
  git add -A && git commit -q -m "update" || true
  git push -u origin HEAD
fi

OWNER=$(gh api user --jq .login)
REPO_URL="https://github.com/$OWNER/$REPO_NAME"

echo
echo "================================================================"
echo " Repo pushed: $REPO_URL"
echo "================================================================"
echo
echo "Opening Render (backend + Postgres + Redis + worker)..."
open "https://render.com/deploy?repo=$REPO_URL" || \
  echo "  → manually visit: https://render.com/deploy?repo=$REPO_URL"

echo
echo "Opening Vercel (frontend)..."
open "https://vercel.com/new/clone?repository-url=$REPO_URL&root-directory=frontend&env=NEXT_PUBLIC_API_BASE&envDescription=Backend%20URL%20from%20Render" || \
  echo "  → manually visit: https://vercel.com/new/clone?repository-url=$REPO_URL&root-directory=frontend"

cat <<MSG

What to do in each browser tab:

  RENDER  → click "Apply" on the blueprint. Wait ~5 min.
            Copy the resulting backend URL (https://adye-backend.onrender.com).

  VERCEL  → set NEXT_PUBLIC_API_BASE to the Render URL, click Deploy.
            You'll get https://${REPO_NAME}.vercel.app.

  Then on Render → adye-backend → Environment, set
  CORS_ORIGINS=["https://${REPO_NAME}.vercel.app"] and Save.

  Open the Vercel URL. Login: admin@adye.local + the password Render
  generated (visible under Environment as FIRST_SUPERUSER_PASSWORD).

MSG
