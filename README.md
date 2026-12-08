# Aaryan Dahal: personal site

A small Flask + Jinja site that is rendered to plain HTML for GitHub Pages. Flask is only used on
my computer, to edit and preview; the published site is static files and needs no server.

Live address (once deployed): https://aaryandahalnp.github.io/

## Project structure

```
app.py                 Flask app: routes, template helpers
build.py               renders every page to dist/ (one command)
charts.py              draws the SVG charts from numbers in content/data/
content/
  profile.py           name, links, intro and About text, Kaggle line
  projects.py          the four projects, the essay entry, the certificate
  data/                numbers behind the charts (JSON), with their source noted
  snippets/            code excerpts shown on project pages (copied verbatim)
  writing/             the essay text as JSON, produced from the .docx
templates/             base.html, index.html, components/, projects/, writing/
static/                css/style.css, js/site.js, fonts/, images/, documents/, favicon.svg
scripts/               one-off helpers: public résumé, essay PDF, data extraction
tests/                 pytest: routes and the static build
.github/workflows/     deploy.yml (tests, build, deploy to GitHub Pages)
dist/                  the finished static site (created by build.py, not committed)
```

There is one small script (`static/js/site.js`, about 50 lines) and no external request: fonts are self-hosted.
The script only highlights the header link for the section you are on and shows which person a dot is in the hero
chart. The site reads and navigates the same without it. Page transitions, the reading-progress bar and the
scroll-in effects are plain CSS (`@view-transition`, scroll-driven animations), so browsers that lack them just
skip the motion. Each project has a colour set in `static/css/style.css` (`[data-theme="..."]`); to recolour a
project, change its four values there. The stylesheet and script URLs carry a content hash (`?v=...`, set in
`app.py`), so a browser never keeps an old copy after a deploy.

## Local development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python app.py
```

Open http://127.0.0.1:5000/. Template, CSS and content edits show up on refresh.
`requirements.txt` has only Flask (that is all the build needs). `requirements-dev.txt` adds pytest and
PyMuPDF (PDF checks and the one-off scripts).

## Build the static site

```bash
python build.py
```

This writes `dist/`. A page like `/projects/redis-lite/` becomes `dist/projects/redis-lite/index.html`, so the
clean URL works on GitHub Pages. To check the result without Flask:

```bash
python -m http.server --directory dist
```

then open http://localhost:8000/. `python build.py --zip` also writes `release/aaryandahalnp-site.zip`
(outside `dist/`).

## Tests

```bash
python -m pytest
```

They check that every route renders, that the build produces every page, that every internal link and asset
exists, that nothing is built at `/why-not-talk-tomorrow/` (that address belongs to the presentation repository),
that excluded content is absent, and that the phone number cannot be found in any published file.

## Deploy to GitHub Pages

Nothing is deployed until you push.

1. Commit this folder to the `main` branch of `AaryanDahalNp/aaryandahalnp.github.io` (see "Push" below).
2. In that repository, open Settings, then Pages, and set **Source** to **GitHub Actions**.
3. The workflow in `.github/workflows/deploy.yml` runs on every push to `main`: install, test, build, upload `dist/`, deploy.
4. Check the Actions tab, then https://aaryandahalnp.github.io/.

`why-not-talk-tomorrow` is a separate repository. Its address, `/why-not-talk-tomorrow/`, keeps working next to
this site and is not part of `dist/`. The essay page on this site lives at `/writing/why-not-talk-tomorrow/`.

## Updating the résumé

The private résumé stays on my computer. The public copy has no phone number and is made with:

```bash
python scripts/make_public_resume.py "/path/to/Aaryan Resume.pdf"
```

The script deletes the number from the PDF's content stream (so it cannot be copied out from under a
box), re-centres the contact line, and moves the link areas so the links still work. It then
writes `static/documents/Aaryan-Dahal-Resume.pdf`. Open the result and click the links before you publish.
If I change the LaTeX template, the script may print a warning; the cleanest fix is a second `.tex` build with no phone number.

## Adding a new project

1. Add a dictionary to `PROJECTS` in `content/projects.py` (slug, titles, dates, tech, the three homepage
   paragraphs, repository link or `None`). Order in the list is the order on the page.
2. Create `templates/projects/<name>.html` that extends `projects/_layout.html` and fills the `dek` and `body` blocks. Copy an existing page for the structure.
3. Add the entry to `templates/index.html`. Run `python -m pytest`. The build and sitemap pick the page up automatically.

## Adding a new article

Add an entry to `WRITING` in `content/projects.py` and a template in `templates/writing/`. For a Word
document, `python scripts/convert_essay.py "essay.docx"` (needs pandoc) produces the JSON that the template reads. Keep the original .docx outside the repository.

## Updating project descriptions

Homepage text is in `content/projects.py`. Longer write-ups are in the project templates. Numbers in charts are in `content/data/*.json`; each file says where its numbers came from.
`python scripts/extract_har_data.py /path/to/activity-recognition-model` regenerates the per-person data from the project's result files.

## Changing typography and colours

Everything is controlled by the custom properties at the top of `static/css/style.css`:
`--paper`, `--ink`, `--accent`, `--serif`, `--sans`, and the type and space scales. Charts use the same variables.
The fonts are Fraunces (headings), Source Sans 3 (text) and Source Serif 4 (the essay), all under the SIL Open Font License; licences are in `static/fonts/`.

## Push

```bash
git remote add origin https://github.com/AaryanDahalNp/aaryandahalnp.github.io.git
git push -u origin main
```

Before pushing, run `git status` and `git diff --cached --stat` and check that only site files are staged.
