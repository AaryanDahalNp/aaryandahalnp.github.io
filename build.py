"""Render the whole site to plain HTML files in dist/, ready for GitHub Pages.

    python build.py            # writes dist/
    python build.py --zip      # also writes release/aaryandahalnp-site.zip (outside dist/)

How it works: the Flask app is asked for each page with its built-in test client, and the
response body is saved as <route>/index.html. A route like /projects/redis-lite/ becomes
dist/projects/redis-lite/index.html, so GitHub Pages serves it at the same clean URL.
There is no extra dependency (Frozen-Flask would do the same job, but this is short enough to read).
"""
import shutil
import sys
import zipfile
from pathlib import Path

from app import app
from content.projects import PROJECTS, WRITING

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
RELEASE = ROOT / "release"


def page_routes():
    """Every URL that should exist as a static page."""
    routes = ["/"]
    routes += [f"/projects/{p['slug']}/" for p in PROJECTS]
    routes += [f"/writing/{w['slug']}/" for w in WRITING]
    return routes


def write(out_dir, route, body):
    """'/projects/x/' -> out_dir/projects/x/index.html; '/robots.txt' -> out_dir/robots.txt."""
    relative = route.lstrip("/")
    target = out_dir / relative / "index.html" if route.endswith("/") else out_dir / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(body)


def build(out_dir=DIST):
    out_dir = Path(out_dir)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    client = app.test_client()
    for route in page_routes() + ["/sitemap.xml", "/robots.txt", "/404.html"]:
        response = client.get(route)
        if response.status_code != 200:
            raise RuntimeError(f"{route} returned {response.status_code}")
        write(out_dir, route, response.data)

    shutil.copytree(ROOT / "static", out_dir / "static")
    (out_dir / ".nojekyll").write_text("")  # tell GitHub Pages not to run Jekyll over the output
    return out_dir


def make_zip(site_dir):
    RELEASE.mkdir(exist_ok=True)
    archive = RELEASE / "aaryandahalnp-site.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(site_dir.rglob("*")):
            if path.is_file():
                zf.write(path, path.relative_to(site_dir))
    return archive


if __name__ == "__main__":
    site = build()
    print(f"Built {sum(1 for p in site.rglob('*') if p.is_file())} files in {site}")
    if "--zip" in sys.argv:
        print("Wrote", make_zip(site))
