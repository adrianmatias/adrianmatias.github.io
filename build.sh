#!/usr/bin/env bash
# Build the PDF CV (adrian_matias_cv.pdf and cv.pdf at root so existing links never break)
# from cv.md. The interactive HTML CV lives at cv/index.html and is edited directly.
set -euo pipefail
cd "$(dirname "$0")"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
python3 md2html.py cv.md "$work/cv.html" >/dev/null
chromium --headless --disable-gpu --no-sandbox --no-pdf-header-footer   --print-to-pdf="$PWD/adrian_matias_cv.pdf" "file://$work/cv.html" >/dev/null 2>&1
cp adrian_matias_cv.pdf cv.pdf
pages=$(pdfinfo adrian_matias_cv.pdf | awk '/^Pages:/ {print $2}')
echo "built adrian_matias_cv.pdf and cv.pdf (${pages} pages, $(wc -c < adrian_matias_cv.pdf) bytes)"
