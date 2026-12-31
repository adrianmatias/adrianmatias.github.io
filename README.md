# adrianmatias.github.io

Umbrella site and CV for **Adrian Matias** hosted at [taoaieng.io](https://taoaieng.io/).

- `/` (`index.html`) — main umbrella: consulting (fees, booking, data/IP privacy), background, products & open source, writing & podcast
- `/cv/` (`cv/index.html`) — interactive HTML CV (edit directly; offers the static PDF via `download="adrian_matias_cv.pdf"` buttons)
- `/vendor/` (`vendor/index.html`) — printable vendor, IP and data-privacy brief with sample audit report outline
- `/principles/` — working principles
- `/adrian_matias_cv.pdf` and `/cv.pdf` — PDF CV built from `cv.md` (kept at root so existing links never break)
- `/llms.txt`, `/sitemap.xml`, `/robots.txt` — LLM and crawler discovery
- `/pub/` — served by the sibling repo `adrianmatias/pub` (GitHub Pages project site under `taoaieng.io/pub/`)

## Update flow

- Umbrella home: edit `index.html` (and `llms.txt` / `sitemap.xml` if links or terms change).
- CV PDF: edit `cv.md` and run `./build.sh`, which rebuilds `adrian_matias_cv.pdf` and `cv.pdf`. Check `Pages:` stays at 3 or fewer.
- CV web page: edit `cv/index.html` directly. Its PDF links use `../adrian_matias_cv.pdf` with `download="adrian_matias_cv.pdf"`.
- Booking link: set `BOOKING_URL` near the top of the `<script>` block in `index.html` to your Cal.com, Calendly, or Google Calendar appointment schedule URL; every `[data-book]` button then opens it in a new tab.

Commit and push `master` (GitHub Pages `build_type: workflow` deploys via `.github/workflows/pages.yml` on every push to `master`, or run `./push.sh`).
