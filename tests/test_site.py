"""Tests for the routes (Flask) and for the static build (dist/).

Run with:  python -m pytest
The build tests render into a temporary folder, so they never touch the real dist/.
"""
import json
import re
from html.parser import HTMLParser
from pathlib import Path

import pytest

from app import create_app
from build import build
from content.projects import PROJECTS, WRITING

ROOT = Path(__file__).resolve().parent.parent
# A US-style phone number such as +1 (555) 123-4567 (a bare digit run would also match DOIs). Written generically so the real number is never in this repository.
PHONE = r"\(\d{3}\)\s*\d{3}[-.\s]\d{4}|\+1[\s.-]*\(?\d{3}"
ROUTES = ["/"] + [f"/projects/{p['slug']}/" for p in PROJECTS] + [f"/writing/{w['slug']}/" for w in WRITING]


@pytest.fixture(scope="module")
def client():
    return create_app().test_client()


@pytest.fixture(scope="module")
def dist(tmp_path_factory):
    return build(tmp_path_factory.mktemp("dist"))


# ---------- Flask routes ----------
@pytest.mark.parametrize("route", ROUTES)
def test_route_renders(client, route):
    response = client.get(route)
    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "<title>" in html and 'name="description"' in html and 'property="og:title"' in html
    assert html.count("<h1") == 1


def test_unknown_page_is_a_helpful_404(client):
    response = client.get("/projects/not-a-project/")
    assert response.status_code == 404
    assert "isn't here" in response.get_data(as_text=True)


def test_home_lists_the_four_projects_in_order(client):
    html = client.get("/").get_data(as_text=True)
    positions = [html.index(f"/projects/{slug}/") for slug in
                 ("activity-recognition", "redis-lite", "syllabus-planner", "agricultural-credit-scoring")]
    assert positions == sorted(positions)


def test_excluded_content_is_not_on_the_site(client):
    banned = ["Ojaswi", "Music Library", "Troll Game", "Certificate Automation", "SAT 1530", "3.91", "Kathmandu Model College"]
    for route in ROUTES:
        html = client.get(route).get_data(as_text=True)
        for word in banned:
            assert word not in html, f"{word!r} should not appear on {route}"


def test_no_phone_number_in_pages(client):
    for route in ROUTES:
        assert not re.search(PHONE, client.get(route).get_data(as_text=True))


def test_essay_text_matches_the_source_json(client):
    essay = json.loads((ROOT / "content" / "writing" / "why_not_talk_tomorrow.json").read_text())
    html = client.get("/writing/why-not-talk-tomorrow/").get_data(as_text=True)
    assert len(essay["body"]) == 10 and len(essay["works_cited"]) == 3
    # Spot-check the opening and closing sentences of the submitted essay survive unchanged.
    assert "My grade 10 friend group used to have an active group chat." in html
    assert "ask what they’ve been up to since the last time we spoke." in html
    assert "Works Cited" in html and "10.1037/pspi0000402" in html


# ---------- Static build ----------
def test_build_writes_clean_urls(dist):
    for route in ROUTES:
        assert (dist / route.strip("/") / "index.html").exists() or route == "/" and (dist / "index.html").exists()
    for name in ("404.html", "sitemap.xml", "robots.txt", ".nojekyll"):
        assert (dist / name).exists(), name


def test_build_does_not_touch_the_existing_presentation_route(dist):
    assert not (dist / "why-not-talk-tomorrow").exists()
    assert (dist / "writing" / "why-not-talk-tomorrow" / "index.html").exists()


def test_documents_are_in_the_build(dist):
    for name in ("Aaryan-Dahal-Resume.pdf", "Embark-Best-Idea-Certificate.pdf", "Why-Not-Talk-Tomorrow-Aaryan-Dahal.pdf"):
        assert (dist / "static" / "documents" / name).stat().st_size > 10_000


class LinkCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key])


def test_every_internal_link_and_asset_exists(dist):
    missing = []
    for page in dist.rglob("*.html"):
        parser = LinkCollector()
        parser.feed(page.read_text(encoding="utf-8"))
        for link in parser.links:
            if re.match(r"(https?:|mailto:|#)", link):
                continue
            path = link.split("#")[0].split("?")[0]
            if not path:
                continue
            target = dist / path.lstrip("/")
            if path.endswith("/"):
                target = target / "index.html"
            if not target.exists():
                missing.append((page.relative_to(dist).as_posix(), link))
    assert not missing, missing


def test_urls_have_no_whitespace_and_sitemap_is_complete(dist):
    sitemap = (dist / "sitemap.xml").read_text()
    urls = re.findall(r"<loc>(.*?)</loc>", sitemap)
    assert len(urls) == len(ROUTES)
    assert all(" " not in u and "%20" not in u for u in urls)
    assert all(u.startswith("https://aaryandahalnp.github.io/") for u in urls)


def test_public_files_hold_no_private_data(dist):
    """The phone number must not be recoverable from any published file, including PDF text."""
    import pymupdf

    for pdf in (dist / "static" / "documents").glob("*.pdf"):
        doc = pymupdf.open(pdf)
        text = "".join(page.get_text() for page in doc)
        assert not re.search(PHONE, text), pdf.name
        for xref in range(1, doc.xref_length()):
            try:
                stream = doc.xref_stream(xref)
            except Exception:
                continue
            assert not re.search(rb"\(\+1\)", stream or b""), (pdf.name, xref)  # the "+1" country code drawn as text
    for path in dist.rglob("*"):
        if path.is_file() and path.suffix in {".html", ".css", ".xml", ".txt", ".svg"}:
            body = path.read_text(encoding="utf-8")
            assert "/Users/" not in body and "Desktop" not in body, path
