#!/usr/bin/env python3
"""Minimal Markdown → HTML converter for the CV, with embedded CSS.
   Uses only the standard library. Supports:
   - Headers (# ## ### ####)
   - Bold (**), italic (*), links [text](url)
   - Bullet lists (- item), horizontal rules (---)
   - Tables (| cell | cell |)
   - <!-- pagebreak --> for page-break-before
"""

import re, sys
from html import escape

CSS = """
  @page { size: A4; margin: 1.5cm 1.7cm 1.4cm 1.7cm; }
  @media print { body { -webkit-print-color-adjust: exact; print-color-adjust: exact; } }
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    font-size: 10.5pt; line-height: 1.48; color: #1a1a1a;
  }
  .pgbr { page-break-before: always; }
  h1 { font-size: 21pt; font-weight: 700; letter-spacing: 2pt; color: #2c3e50;
       text-align: center; text-transform: uppercase; margin: 0 0 4pt 0; }
  h2 { font-size: 9.5pt; font-weight: 700; text-transform: uppercase;
       letter-spacing: 1.2pt; color: #2c3e50; border-bottom: 1pt solid #2c3e50;
       padding-bottom: 2pt; margin: 10pt 0 6pt 0; }
  h3 { font-size: 10pt; font-weight: 700; color: #1a1a1a; margin: 8pt 0 1pt 0; }
  h4 { font-size: 8pt; font-weight: 700; color: #555; text-transform: uppercase;
       letter-spacing: 0.5pt; margin: 6pt 0 2pt 0; }
  h2:first-of-type { margin-top: 0; }
  p { font-size: 9pt; margin-bottom: 4pt; color: #333; }
  p.subtitle { text-align: center; font-size: 8.5pt; color: #555; margin-bottom: 2pt; }
  p.subtitle a { color: #2c3e50; text-decoration: none; }
  p.subtitle2 { text-align: center; font-size: 8pt; color: #777; margin-bottom: 10pt; }
  strong { color: #1a1a1a; }
  a { color: #2c3e50; text-decoration: none; }
  hr { border: none; border-top: 1pt solid #ddd; margin: 8pt 0; }
  ul { list-style: none; padding-left: 0; font-size: 8.5pt; margin-bottom: 6pt; }
  ul li { position: relative; padding-left: 9pt; margin-bottom: 1.5pt; }
  ul li::before { content: "▸"; position: absolute; left: 0; color: #2c3e50; font-size: 6.5pt; }
  table { width: 100%; border-collapse: collapse; font-size: 8.5pt; margin-bottom: 6pt; }
  td { vertical-align: top; padding: 2pt 10pt 2pt 0; }
  td p, td ul { margin-bottom: 1pt; font-size: 8pt; }
  td ul { margin-bottom: 0; }
  td strong { font-size: 8.5pt; }
  .profile p { text-align: justify; font-size: 9pt; line-height: 1.48; }
  .ref { text-align: center; font-size: 8pt; color: #999; font-style: italic; margin-top: 8pt; }
  .role-meta { font-size: 8.5pt; margin-bottom: 2pt; }
  .role-meta strong { color: #2c3e50; font-weight: 600; }
  .role-meta em { font-size: 8pt; color: #888; }
  .role-desc { font-size: 8.5pt; color: #444; margin-bottom: 4pt; }
  .role-sub { font-size: 8pt; font-weight: 700; color: #555; text-transform: uppercase;
              letter-spacing: 0.5pt; margin: 5pt 0 2pt 0; }
"""

INLINE_RE = re.compile(r"""
    (\*\*(.+?)\*\*)   |  # bold
    (?<!\*)\*(?!\*)(.+?)\*(?!\*)  |  # italic
    (\[(.+?)\]\((.+?)\))           # link
""", re.VERBOSE)

def parse_inline(text: str) -> str:
    """Convert **bold**, *italic*, [text](url) inline."""
    def repl(m):
        if m.group(2) is not None:   # bold
            return f"<strong>{m.group(2)}</strong>"
        if m.group(3) is not None:   # italic
            return f"<em>{m.group(3)}</em>"
        if m.group(5) is not None:   # link
            return f'<a href="{m.group(6)}">{m.group(5)}</a>'
        return m.group(0)
    return INLINE_RE.sub(repl, text)

def convert(md_text: str) -> str:
    lines = md_text.split("\n")
    out = []
    i = 0

    def emit(s):
        out.append(s)

    def flush_list(buf):
        if buf:
            emit("<ul>")
            for item in buf:
                emit(f"<li>{parse_inline(item)}</li>")
            emit("</ul>")
            buf.clear()

    list_buf = []       # pending list items
    table_buf = []      # pending table rows (each row is [cells])
    profile_mode = False
    header_mode = False  # between the name (h1) and the first rule: contact lines, centered

    while i < len(lines):
        line = lines[i]

        # pagebreak comment
        if line.strip() == "<!-- pagebreak -->":
            flush_list(list_buf)
            emit('<div class="pgbr"></div>')
            i += 1
            continue

        # Table row (starts and ends with |)
        if line.strip().startswith("|") and line.strip().endswith("|"):
            flush_list(list_buf)
            cells = [c.strip() for c in line.strip()[1:-1].split("|")]
            # Skip separator rows like |---|---|
            if all(re.fullmatch(r"[-: ]+", c) for c in cells):
                i += 1
                continue
            table_buf.append(cells)
            i += 1
            # peek: if next line is NOT a table row, flush the table
            if i >= len(lines) or not (lines[i].strip().startswith("|") and lines[i].strip().endswith("|")):
                emit("<table>")
                for row in table_buf:
                    emit("<tr>")
                    for cell in row:
                        emit(f"<td>{parse_inline(cell)}</td>")
                    emit("</tr>")
                emit("</table>")
                table_buf.clear()
            continue

        # Horizontal rule
        if line.strip() == "---":
            flush_list(list_buf)
            emit("<hr>")
            profile_mode = False
            header_mode = False
            i += 1
            continue

        # Header
        h = re.match(r"^(#{1,4})\s+(.+)", line)
        if h:
            flush_list(list_buf)
            level = len(h.group(1))
            text = parse_inline(h.group(2).strip())
            emit(f"<h{level}>{text}</h{level}>")
            header_mode = level == 1
            # detect Profile section
            if level == 2 and text.upper().strip("</> ") == "PROFILE":
                profile_mode = True
            else:
                profile_mode = False
            i += 1
            continue

        # Bullet list item
        lm = re.match(r"^-\s+(.+)", line)
        if lm:
            text = lm.group(1).strip()
            # Check for multi-line: subsequent lines indented with 2+ spaces
            while i + 1 < len(lines) and re.match(r"^  \S", lines[i + 1]):
                i += 1
                text += " " + lines[i].strip()
            list_buf.append(text)
            i += 1
            continue

        # Empty line: flush list
        if line.strip() == "":
            flush_list(list_buf)
            i += 1
            continue

        # Bold-only line (subtitle / role-sub)
        bm = re.match(r"^\*\*(.+?)\*\*\s*$", line)
        if bm:
            flush_list(list_buf)
            text = bm.group(1).strip()
            # Determine if it's a role-meta line (contains pipe/separator)
            if "|" in text or "—" in text:
                emit(f'<p class="role-meta">{parse_inline(line)}</p>')
            else:
                emit(f'<p class="role-sub">{text.upper()}</p>')
            i += 1
            continue

        # Italic-only line
        im = re.match(r"^\*(.+?)\*\s*$", line)
        if im:
            flush_list(list_buf)
            text = parse_inline(line)
            emit(f'<p class="subtitle2">{text}</p>')
            i += 1
            continue

        # Normal paragraph (possibly with inline formatting)
        flush_list(list_buf)
        # Merge continuation lines
        para = line
        while i + 1 < len(lines) and lines[i + 1].strip() and \
              not re.match(r"^(#{1,4}\s|\*\*.*\*\*\s*$|\*.*\*\s*$|---$|\||<!--|-\s)", lines[i + 1].strip()) and \
              not lines[i + 1].strip().startswith("|"):
            i += 1
            para += " " + lines[i].strip()

        cls = "subtitle" if header_mode else ("profile" if profile_mode else "")
        emit(f'<p class="{cls}">{parse_inline(para.strip())}</p>' if cls else f"<p>{parse_inline(para.strip())}</p>")
        i += 1

    flush_list(list_buf)

    # Detect "References" paragraph at end; add class
    body = "\n".join(out)
    body = re.sub(
        r"<p>\*?(References available on request)\*?</p>",
        r'<p class="ref">\1</p>', body
    )

    return body

def web_html(md):
    """Standalone web CV with canonical URL, back-to-umbrella nav and root-relative PDF links."""
    body = convert(md)
    # In the header paragraph, rewrite adrian_matias_cv.pdf if present; add PDF download link in nav bar
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<link rel="icon" href="/favicon.ico">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CV · Adrian Matias</title>
<meta name="description" content="Full curriculum vitae of Adrian Matias, independent ML and AI systems engineer.">
<link rel="canonical" href="https://taoaieng.io/cv/">
<style>{CSS}
html, body {{ background: #ffffff; color: #1a1a1a; }}
.topbar {{ max-width: 19.6cm; margin: 0 auto; padding: 16px 8px 8px; font: 13px system-ui, sans-serif; display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; }}
.topbar a {{ color: #2c3e50; text-decoration: none; border-bottom: 1px solid #b8c2cc; }}
</style>
</head>
<body>
<div class="topbar">
  <span><a href="../">&larr; taoaieng.io (Home &amp; Consulting)</a></span>
  <span><a href="../adrian_matias_cv.pdf" download>Download PDF CV</a> &nbsp;·&nbsp; <a href="/principles/">Principles</a> &nbsp;·&nbsp; <a href="/pub/">Writing (/pub)</a></span>
</div>
{body}
</body>
</html>"""

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 md2html.py input.md [output.html]", file=sys.stderr)
        sys.exit(1)

    with open(sys.argv[1]) as f:
        md = f.read()

    body = convert(md)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Adrian Matias — CV</title>
<style>{CSS}</style>
</head>
<body>
{body}
</body>
</html>"""

    outpath = sys.argv[2] if len(sys.argv) > 2 else sys.argv[1].replace(".md", ".html")
    with open(outpath, "w") as f:
        f.write(html)
    print(f"Wrote {outpath} ({len(html)} bytes)")

if __name__ == "__main__":
    main()
