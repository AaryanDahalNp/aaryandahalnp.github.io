"""Small SVG charts, drawn from the numbers in content/data/.

Each function returns an inline <svg> (marked safe for Jinja) with a title and description for
screen readers. Colours and fonts come from CSS classes in static/css/style.css, so a chart
changes with the rest of the site. No plotting library is needed.
"""
from html import escape

from markupsafe import Markup

W = 480  # every chart uses a 480-unit-wide viewBox; CSS scales it to the column


def _svg(uid, title, desc, height, body):
    return Markup(
        f'<svg class="chart" viewBox="0 0 {W} {height}" role="img" aria-labelledby="{uid}-t {uid}-d" '
        f'width="{W}" height="{height}">'
        f'<title id="{uid}-t">{escape(title)}</title><desc id="{uid}-d">{escape(desc)}</desc>{body}</svg>'
    )


def person_scores(uid, data, title, desc):
    """Every person's score, sorted low to high, with the mean marked. y axis starts at 0.5."""
    values = sorted(data["people"].items(), key=lambda kv: kv[1])
    left, right, top, bottom = 44, 12, 18, 40
    height = 250
    plot_w, plot_h = W - left - right, height - top - bottom
    lo, hi = 0.5, 1.0

    def y(v):
        return top + plot_h * (hi - v) / (hi - lo)

    def x(i):
        return left + plot_w * (i + 0.5) / len(values)

    parts = []
    for tick in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
        parts.append(f'<line class="grid" x1="{left}" x2="{W - right}" y1="{y(tick):.1f}" y2="{y(tick):.1f}"/>')
        parts.append(f'<text class="tick" x="{left - 6}" y="{y(tick) + 4:.1f}" text-anchor="end">{tick:.1f}</text>')
    parts.append(f'<line class="mean" x1="{left}" x2="{W - right}" y1="{y(data["mean"]):.1f}" y2="{y(data["mean"]):.1f}"/>')
    parts.append(f'<text class="label" x="{W - right}" y="{y(data["mean"]) + 17:.1f}" text-anchor="end">mean 0.926</text>')
    for i, (person, v) in enumerate(values):
        cls = "dot worst" if i == 0 else "dot"
        parts.append(f'<line class="stem" x1="{x(i):.1f}" x2="{x(i):.1f}" y1="{y(0.5):.1f}" y2="{y(v):.1f}"/>')
        parts.append(f'<circle class="{cls}" cx="{x(i):.1f}" cy="{y(v):.1f}" r="4.2"/>')
    worst_person, worst = values[0]
    parts.append(
        f'<text class="label" x="{x(0) + 10:.1f}" y="{y(worst) - 4:.1f}">person {worst_person}: {worst:.2f}</text>'
    )
    parts.append(f'<text class="axis" x="{left + plot_w / 2:.1f}" y="{height - 6}" text-anchor="middle">'
                 f'30 people, sorted from lowest to highest score</text>')
    parts.append(f'<text class="axis" transform="translate(11 {top + plot_h / 2:.1f}) rotate(-90)" text-anchor="middle">macro-F1</text>')
    return _svg(uid, title, desc, height, "".join(parts))


def interval_rows(uid, rows, title, desc, lo=0.0, hi=1.0, ticks=(0, 0.25, 0.5, 0.75, 1.0), xlabel="macro-F1"):
    """One row per result: a label line, then a dot with its 95% interval on a shared axis.

    rows: list of dicts with label, mean, lo, hi, and optionally series ("a"/"b"/"c") for colour.
    """
    left, right = 12, 14
    row_h, top = 46, 8
    plot_w = W - left - right
    height = top + row_h * len(rows) + 36

    def x(v):
        return left + plot_w * (v - lo) / (hi - lo)

    parts = []
    for tick in ticks:
        parts.append(f'<line class="grid" x1="{x(tick):.1f}" x2="{x(tick):.1f}" y1="{top}" y2="{height - 30}"/>')
        parts.append(f'<text class="tick" x="{x(tick):.1f}" y="{height - 14}" text-anchor="middle">{tick:g}</text>')
    for i, row in enumerate(rows):
        yy = top + row_h * i
        series = row.get("series", "a")
        parts.append(f'<text class="label" x="{left}" y="{yy + 15}">{escape(row["label"])}</text>')
        parts.append(f'<line class="ci {series}" x1="{x(row["lo"]):.1f}" x2="{x(row["hi"]):.1f}" y1="{yy + 31}" y2="{yy + 31}"/>')
        parts.append(f'<circle class="dot {series}" cx="{x(row["mean"]):.1f}" cy="{yy + 31}" r="5"/>')
        anchor, tx = ("start", x(row["hi"]) + 8) if x(row["hi"]) < W - 70 else ("end", x(row["lo"]) - 8)
        parts.append(f'<text class="value" x="{tx:.1f}" y="{yy + 35}" text-anchor="{anchor}">{row["mean"]:.3f}</text>')
    parts.append(f'<text class="axis" x="{left + plot_w / 2:.1f}" y="{height - 1}" text-anchor="middle">{escape(xlabel)}</text>')
    return _svg(uid, title, desc, height, "".join(parts))


def bars(uid, rows, title, desc, unit="ms", hi=None):
    """Plain horizontal bars with the value written at the end. rows: label, value, series."""
    left, right = 12, 70
    row_h, top = 48, 6
    hi = hi or max(r["value"] for r in rows)
    plot_w = W - left - right
    height = top + row_h * len(rows)
    parts = []
    for i, row in enumerate(rows):
        yy = top + row_h * i
        width = max(plot_w * row["value"] / hi, 2.5)
        parts.append(f'<text class="label" x="{left}" y="{yy + 14}">{escape(row["label"])}</text>')
        parts.append(f'<rect class="bar {row.get("series", "a")}" x="{left}" y="{yy + 21}" width="{width:.1f}" height="18"/>')
        parts.append(f'<text class="value" x="{left + width + 8:.1f}" y="{yy + 35}">{row["value"]:g} {unit}</text>')
    return _svg(uid, title, desc, height, "".join(parts))
