#!/usr/bin/env bash
# Full HTML build with notebook execution — matches .github/workflows/deploy.yml.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if ! command -v myst >/dev/null 2>&1; then
  echo "myst not found. Install: pip install -r requirements.txt" >&2
  exit 1
fi

echo "Checking chapter template, citations, and figures..."
python scripts/check-chapters.py

echo "Checking captions and glossary use..."
python scripts/book_metrics.py --check > /dev/null

echo "Checking that the apps index lists every app..."
python scripts/build-apps-index.py --check
echo "Checking prose style (report-only; see scripts/check-style.py)..."
python scripts/check-style.py || true

cd book
echo "Running: myst build --html --execute (same as CI deploy)..."
myst build --html --execute
# Mirror the deploy workflow: copy bundled web apps to a stable top-level path.
rm -rf _build/html/apps
cp -r apps _build/html/apps
echo "OK: book built with all notebooks executed."
