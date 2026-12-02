#!/usr/bin/env bash
# Build the PDF CV from cv.md: adrian_matias_cv.pdf (linked from the site) and cv.pdf (same file,
# kept for links already shared). Needs python3 and chromium.
set -euo pipefail
cd "$(dirname "$0")"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
python3 md2html.py cv.md "$work/cv.html" >/dev/null
chromium --headless --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$PWD/adrian_matias_cv.pdf" "file://$work/cv.html" >/dev/null 2>&1
cp adrian_matias_cv.pdf cv.pdf
echo "built adrian_matias_cv.pdf and cv.pdf ($(wc -c < adrian_matias_cv.pdf) bytes)"
