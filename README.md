# adrianmatias.github.io

Personal site / online CV for **Adrian Matias** — Senior AI Engineer.

Live: https://adrianmatias.github.io/

## Contents

| File | Role |
|------|------|
| `index.html` | Dark, single-file CV + portfolio (no build step) |
| `adrian_matias_cv.pdf` | Printable CV, linked from the site |
| `cv.pdf` | Same file, kept for links already shared |
| `cv.md` | Markdown source of the CV |
| `md2html.py`, `build.sh` | Build the PDF from `cv.md` (python3 + chromium) |

## Design

- Zero runtime dependencies (inline CSS/JS only)
- Hierarchical detail: experience blocks expand/collapse
- Dark theme, sticky nav, mobile menu
- Same narrative as the PDF CV (Sr AI Eng / VET at a Big Four firm / GenAI)

## Local preview

```bash
cd ~/pro/adrianmatias.github.io
python3 -m http.server 8765
```

## Update flow

1. Edit `cv.md`
2. `./build.sh` (writes `adrian_matias_cv.pdf` and `cv.pdf`; check it is still 3 pages)
3. Sync the bullets into `index.html`
4. Commit and push `master` (GitHub Pages from root)

## License

MITNC-1.0 (see [LICENSE](LICENSE)).
