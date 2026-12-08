"""Make the public copy of the résumé: the same PDF without the phone number.

    python scripts/make_public_resume.py "/path/to/private resume.pdf"

Writes static/documents/Aaryan-Dahal-Resume.pdf.

Why not just draw a white box over the number? Because the digits would still be in the file
and anyone could select and copy them. This script deletes the text from the page's content
stream, so nothing is left to recover. It then re-centres the contact line and moves the
email / GitHub / LinkedIn underlines and link areas to match, so the links still work.

It is written for the PDF that LaTeX (pdfTeX) produces from my résumé template. If you
recompile with a different template the pattern below may not match; the script then falls
back to a plain redaction and tells you to check the result by eye. The cleanest long-term fix
is to compile a second version of the .tex file that simply has no phone number.

Needs PyMuPDF (pip install -r requirements-dev.txt). It is not needed to build the site.
"""
import re
import sys
from pathlib import Path

import pymupdf

OUT = Path(__file__).resolve().parent.parent / "static" / "documents" / "Aaryan-Dahal-Resume.pdf"

# In pdfTeX output the phone number is one TJ operator, followed by a TJ drawing the "|" separator:
#   [-333(+1)-334(\050###\051)-333(###-####)]TJ /F53 9.9626 Tf [-500(j)]TJ   (digits shown as #)
PHONE_TJ = re.compile(r"/F\d+ [\d.]+ Tf \[-?\d+\(\+1\)[^\]]*?\(\d{3}-\d{4}\)\]TJ/F\d+ [\d.]+ Tf \[-?\d+\(j\)\]TJ")
PHONE_TEXT = re.compile(r"\+?1?[\s-]*\(?\d{3}\)?[\s.-]*\d{3}[\s.-]*\d{4}")


def words_by_text(page):
    return {w[4]: pymupdf.Rect(w[:4]) for w in page.get_text("words")}


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"expected exactly one {old!r} in the page stream")
    return text.replace(old, new)


def remove_phone_and_recentre(doc):
    page = doc[0]
    xref = page.get_contents()[0]
    stream = doc.xref_stream(xref).decode("latin1")
    if len(PHONE_TJ.findall(stream)) != 1:
        return False

    before = words_by_text(page)
    links = [l for l in page.get_links() if l["from"].y0 < 100]  # the contact-line links

    doc.update_stream(xref, PHONE_TJ.sub("", stream).encode("latin1"))
    page = doc[0]
    after = words_by_text(page)

    # Everything after the phone slid left by email_delta. To keep the line centred, the
    # left part moves right by half of that and the right part moves left by half of it.
    email = "aaryandahal2064@gmail.com"
    email_delta = after[email].x0 - before[email].x0
    left_shift = -email_delta / 2
    right_shift = email_delta + left_shift

    stream = doc.xref_stream(xref).decode("latin1")
    # The line starts at a relative move from the name; nudge it right.
    stream = re.sub(r"(-112\.941) (-18\.269 Td)", lambda m: f"{-112.941 + left_shift:.3f} {m.group(2)}", stream, count=1)
    # GitHub and LinkedIn are separate text blocks placed with absolute coordinates, and each
    # underline is a separate drawn line; move them all by the right-hand shift.
    for y, x in (("709.984", "416.841"), ("709.984", "459.252")):
        stream = replace_once(stream, f"{x} {y} Td", f"{float(x) + right_shift:.3f} {y} Td")
    for cm in ("288.407 706.652", "422.93 708.589", "465.34 708.589"):
        x, y = cm.split()
        stream = replace_once(stream, f"1 0 0 1 {cm} cm", f"1 0 0 1 {float(x) + right_shift:.3f} {y} cm")
    doc.update_stream(xref, stream.encode("latin1"))

    for link in links:
        link["from"] = pymupdf.Rect(link["from"]) + (right_shift, 0, right_shift, 0)
        page.update_link(link)
    return True


def plain_redaction(doc):
    page = doc[0]
    for match in PHONE_TEXT.finditer(page.get_text()):
        for hit in page.search_for(match.group(0).strip()):
            page.add_redact_annot(hit)
    page.apply_redactions()


def main(source):
    doc = pymupdf.open(source)
    if not remove_phone_and_recentre(doc):
        print("WARNING: expected LaTeX pattern not found; using plain redaction. Check the result by eye.")
        plain_redaction(doc)
    doc.set_metadata({"title": "Aaryan Dahal - Resume", "author": "Aaryan Dahal"})
    doc.del_xml_metadata()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT, garbage=4, deflate=True, clean=True)
    print("wrote", OUT)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
