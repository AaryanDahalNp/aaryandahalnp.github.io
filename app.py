"""The portfolio as a small Flask app.

    python app.py          # local development server at http://127.0.0.1:5000
    python build.py        # render every page to static HTML in dist/ for GitHub Pages

Pages are plain Jinja templates. Words live in content/, charts are drawn from numbers in
content/data/, and the look lives in static/css/style.css.
"""
import json
from pathlib import Path

from flask import Flask, abort, render_template
from markupsafe import Markup

import charts
from content.profile import PROFILE, SITE_URL
from content.projects import CERTIFICATE, PROJECTS, PROJECTS_BY_SLUG, WRITING, WRITING_BY_SLUG

ROOT = Path(__file__).resolve().parent


def load_json(relative_path):
    return json.loads((ROOT / "content" / relative_path).read_text(encoding="utf-8"))


def asset_version():
    """Short hash of the CSS and JS, appended to their URLs so a browser never keeps an old stylesheet."""
    import hashlib
    h = hashlib.md5()
    for name in ("css/style.css", "js/site.js"):
        path = ROOT / "static" / name
        if path.exists():
            h.update(path.read_bytes())
    return h.hexdigest()[:8]


def create_app():
    app = Flask(__name__)
    app.url_map.strict_slashes = True  # /projects/redis-lite/ is the one real URL

    @app.context_processor
    def shared_context():
        return {
            "profile": PROFILE,
            "projects": PROJECTS,
            "writing": WRITING,
            "certificate": CERTIFICATE,
            "site_url": SITE_URL,
            "asset_v": asset_version(),
            "charts": charts,
            "load_json": load_json,
            "snippet": lambda name: (ROOT / "content" / "snippets" / name).read_text(encoding="utf-8"),
        }

    @app.template_filter("raw")
    def raw_html(text):
        """Essay paragraphs come from the .docx as small pieces of HTML (<em>, <a>); trust them."""
        return Markup(text)

    @app.route("/")
    def home():
        return render_template(
            "index.html",
            page_title="Aaryan Dahal | Computer science student at Howard University",
            page_description=(
                "Aaryan Dahal is a first-year computer science student at Howard University. "
                "Projects in machine learning and systems programming, with code and measurements."
            ),
            page_path="/",
            current="home",
        )

    @app.route("/projects/<slug>/")
    def project(slug):
        item = PROJECTS_BY_SLUG.get(slug) or abort(404)
        return render_template(
            item["template"],
            project=item,
            page_title=f"{item['short_title']} | Aaryan Dahal",
            page_description=item["description"],
            page_path=f"/projects/{slug}/",
            current="work",
            theme=item["theme"],
        )

    @app.route("/writing/<slug>/")
    def article(slug):
        item = WRITING_BY_SLUG.get(slug) or abort(404)
        return render_template(
            item["template"],
            article=item,
            essay=load_json("writing/why_not_talk_tomorrow.json"),
            page_title=f"{item['title']} | Aaryan Dahal",
            page_description=item["description"],
            page_path=f"/writing/{slug}/",
            current="writing",
            theme=item["theme"],
            reading_page=True,
        )

    @app.route("/sitemap.xml")
    def sitemap():
        paths = ["/"] + [f"/projects/{p['slug']}/" for p in PROJECTS] + [f"/writing/{w['slug']}/" for w in WRITING]
        body = render_template("sitemap.xml", urls=[SITE_URL + p for p in paths])
        return body, 200, {"Content-Type": "application/xml"}

    @app.route("/robots.txt")
    def robots():
        return f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", 200, {"Content-Type": "text/plain"}

    def render_404():
        return render_template(
            "404.html", page_title="Page not found | Aaryan Dahal", page_description="Page not found.",
            page_path="/404.html", current="",
        )

    @app.route("/404.html")
    def not_found_page():
        """The same page the error handler shows. build.py saves it as dist/404.html for GitHub Pages."""
        return render_404()

    @app.errorhandler(404)
    def not_found(_error):
        return render_404(), 404

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
