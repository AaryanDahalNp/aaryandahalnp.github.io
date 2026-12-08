"""Typeset the essay as a PDF in the layout of the submitted paper (MLA style).

    python scripts/make_essay_pdf.py

Reads content/writing/why_not_talk_tomorrow.json (made by convert_essay.py from the original .docx)
and writes static/documents/Why-Not-Talk-Tomorrow-Aaryan-Dahal.pdf.

The layout copies the .docx: US Letter, 1 inch margins, Times 12 pt, double spaced, first-line
indent of half an inch, "Dahal <page>" at the top right, Works Cited on its own page with a
hanging indent. The text itself is not touched.

Needs Playwright and Google Chrome (pip install playwright; it drives the Chrome you already have, so
no browser download is needed). They are only used here and are not needed to build the site.
"""
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
essay = json.loads((ROOT / "content" / "writing" / "why_not_talk_tomorrow.json").read_text(encoding="utf-8"))

CSS = """
@page {
  size: Letter;
  margin: 1in;
  @top-right { content: "Dahal " counter(page); font: 12pt "Times New Roman", Times, serif; margin-top: 0.5in; vertical-align: bottom; padding-bottom: 0.2in; }
}
html { font: 12pt/2 "Times New Roman", Times, "Liberation Serif", serif; }
body { margin: 0; }
p { margin: 0; text-indent: 0.5in; orphans: 2; widows: 2; }
p.heading { text-indent: 0; }
h1 { font: inherit; text-align: center; margin: 0; }
.cited-page { break-before: page; }
.cited-page h2 { font: inherit; text-align: center; margin: 0; }
.cited { padding-left: 0.5in; text-indent: -0.5in; }
a { color: inherit; text-decoration: none; overflow-wrap: anywhere; }
"""

heading = "".join(f'<p class="heading">{line}</p>' for line in essay["heading_lines"])
body = "".join(f"<p>{p}</p>" for p in essay["body"])
cited = "".join(f'<p class="cited">{c}</p>' for c in essay["works_cited"])
html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{essay['title']}</title>
<meta name="author" content="Aaryan Dahal"></head><body>
{heading}<h1>{essay['title']}</h1>{body}
<div class="cited-page"><h2>Works Cited</h2>{cited}</div></body></html>"""

out = ROOT / "static" / "documents" / "Why-Not-Talk-Tomorrow-Aaryan-Dahal.pdf"
html = html.replace("</head>", f"<style>{CSS}</style></head>")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"  # change on Windows or Linux
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME)
    page = browser.new_page()
    page.set_content(html)
    page.pdf(path=str(out), prefer_css_page_size=True, print_background=False)
    browser.close()

# Chrome writes its own user-agent string into the file's metadata; replace it with plain details.
import pymupdf  # noqa: E402  (PyMuPDF, from requirements-dev.txt)
doc = pymupdf.open(out)
doc.set_metadata({"title": essay["title"], "author": "Aaryan Dahal", "creator": "", "producer": ""})
tmp = out.with_suffix(".tmp.pdf")
doc.save(tmp, garbage=3, deflate=True)
doc.close()
tmp.replace(out)
print("wrote", out)
