# Aaryan Dahal: personal site

Live: https://aaryandahalnp.github.io/

A small Flask + Jinja site, built to plain HTML for GitHub Pages.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python build.py
```

The finished site is written to `dist/`. To view it:

```bash
python -m http.server --directory dist 8000
```

Then open http://127.0.0.1:8000/.
