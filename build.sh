#!/usr/bin/env bash
# Build the PDF CV (adrian_matias_cv.pdf and cv.pdf at root so existing links never break)
# and the web CV at cv/index.html from the single source cv.md.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p cv
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
python3 md2html.py cv.md "$work/cv.html" >/dev/null
chromium --headless --disable-gpu --no-sandbox --no-pdf-header-footer   --print-to-pdf="$PWD/adrian_matias_cv.pdf" "file://$work/cv.html" >/dev/null 2>&1
cp adrian_matias_cv.pdf cv.pdf
python3 -c 'import pathlib, md2html; p = pathlib.Path("cv.md"); (pathlib.Path("cv") / "index.html").write_text(md2html.web_html(p.read_text(encoding="utf-8")), encoding="utf-8")'
pages=$(pdfinfo adrian_matias_cv.pdf | awk '/^Pages:/ {print $2}')
echo "built adrian_matias_cv.pdf, cv.pdf (${pages} pages, $(wc -c < adrian_matias_cv.pdf) bytes) and cv/index.html"
