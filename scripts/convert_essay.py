"""Convert the essay .docx into the HTML fragments the Writing page uses.

    python scripts/convert_essay.py "/path/to/Research Essay.docx"

Needs pandoc (https://pandoc.org). It writes content/writing/why_not_talk_tomorrow.json with the
heading lines, the body paragraphs and the Works Cited entries, word for word as submitted.
Nothing is reworded; if the essay changes, run this again and review the diff.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

docx = sys.argv[1]
html = subprocess.run(["pandoc", docx, "-t", "html", "--wrap=none"], capture_output=True, text=True, check=True).stdout
paragraphs = re.findall(r"<p>(.*?)</p>", html, re.S)

heading_lines = paragraphs[:4]        # author, instructor, course, date (the MLA heading block)
title = paragraphs[4]
works_cited_at = paragraphs.index("Works Cited")
body = paragraphs[5:works_cited_at]
works_cited = paragraphs[works_cited_at + 1:]

out = {"heading_lines": heading_lines, "title": title, "body": body, "works_cited": works_cited}
dest = Path(__file__).resolve().parent.parent / "content" / "writing" / "why_not_talk_tomorrow.json"
dest.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
print(f"{len(body)} body paragraphs, {len(works_cited)} works cited entries ->", dest)
