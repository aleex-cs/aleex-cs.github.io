"""Build the static site from build/content.py.

    python build/build.py

Writes index.html (English), es/index.html, it/index.html and resume.json
at the repository root. No dependencies beyond the Python standard library.
"""

from __future__ import annotations

import html
import json
from urllib.parse import urljoin
import math
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import content as C  # noqa: E402
from content import T  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LANGS = ["en", "es", "it"]
PATHS = {"en": "", "es": "es/", "it": "it/"}
NOW = date(2026, 11, 27)

MONTHS = {
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"],
    "it": ["gen", "feb", "mar", "apr", "mag", "giu", "lug", "ago", "set", "ott", "nov", "dic"],
}

WORDS = {
    "before": T("before", "antes", "prima"),
    "after": T("after", "después", "dopo"),
    "sources": T("sources", "fuentes", "fonti"),
    "records": T("records", "registros", "record"),
    "variables": T("variables", "variables", "variabili"),
    "tests": T("one bar per test", "una barra por contraste", "una barra per test"),
    "selected": T("selected", "seleccionadas", "selezionate"),
    "ongoing": T("ongoing", "en curso", "in corso"),
}

# ---------------------------------------------------------------- icons
# 24x24 stroke icons, drawn for this site.

ICONS = {
    "absence": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M10 13.5l4 4M14 13.5l-4 4"/>',
    "contract": '<path d="M13 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h4"/><path d="M13 3l5 5h-5z"/><circle cx="17" cy="17" r="4"/><path d="M17 15v2l1.5 1"/>',
    "skills": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/><path d="M3 17.5l9 5 9-5"/>',
    "interview": '<path d="M4 4h10a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H9l-4 3v-3H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="M19 8h1a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-1v3l-3-3h-3"/>',
    "plan": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V2.5h6V4M9 12l2 2 4-4M9 17h6"/>',
    "org": '<rect x="9" y="3" width="6" height="5" rx="1"/><rect x="3" y="16" width="6" height="5" rx="1"/><rect x="15" y="16" width="6" height="5" rx="1"/><path d="M12 8v4M6 16v-4h12v4"/>',
    "users": '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6.5 7-6.5 1.6 0 3 .4 4.2 1"/><rect x="15" y="14" width="7" height="6" rx="1"/><path d="M16.8 14v-1.8a1.7 1.7 0 0 1 3.4 0V14"/>',
    "api": '<path d="M8 4C6 4 5 5 5 7v2c0 1.5-1 2.3-2 3 1 .7 2 1.5 2 3v2c0 2 1 3 3 3M16 4c2 0 3 1 3 3v2c0 1.5 1 2.3 2 3-1 .7-2 1.5-2 3v2c0 2-1 3-3 3"/><path d="M10 12h.01M14 12h.01"/>',
    "reports": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7.5l9 6 9-6"/>',
    "trace": '<circle cx="5" cy="5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="19" r="2"/><circle cx="19" cy="5" r="2"/><path d="M6.5 6.5l4 4M13.5 13.5l4 4M17.5 6.5l-4 4"/>',
    "help": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="M5.6 5.6l3.9 3.9M14.5 14.5l3.9 3.9M18.4 5.6l-3.9 3.9M9.5 14.5l-3.9 3.9"/>',
    "support": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/><path d="M19 20c0 1.2-1 2-3 2h-3"/>',
    "ai": '<path d="M11 3l1.8 5.2L18 10l-5.2 1.8L11 17l-1.8-5.2L4 10l5.2-1.8z"/><path d="M18.5 14.5l.8 2.2 2.2.8-2.2.8-.8 2.2-.8-2.2-2.2-.8 2.2-.8z"/>',
    "rigor": '<path d="M3 20h18"/><path d="M4 20c3 0 4.5-13 8-13s5 13 8 13"/><path d="M12 7v13" stroke-dasharray="2 2.5"/>',
    "stack": '<rect x="3" y="3" width="18" height="5" rx="1.5"/><rect x="3" y="10" width="18" height="5" rx="1.5"/><rect x="3" y="17" width="18" height="4" rx="1.5"/><path d="M7 5.5h.01M7 12.5h.01"/>',
    "people": '<circle cx="12" cy="7" r="3.5"/><path d="M5 21c0-4 3-7 7-7s7 3 7 7"/><path d="M17.5 4.5l1.5-1.5M19.5 8h2"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><rect x="9" y="11" width="6" height="5" rx="1"/><path d="M10.2 11V9.6a1.8 1.8 0 0 1 3.6 0V11"/>',
    "doc": '<path d="M3 5h6a3 3 0 0 1 3 3v12a2.5 2.5 0 0 0-2.5-2.5H3z"/><path d="M21 5h-6a3 3 0 0 0-3 3v12a2.5 2.5 0 0 1 2.5-2.5H21z"/>',
    "spark": '<path d="M11 3l1.8 5.2L18 10l-5.2 1.8L11 17l-1.8-5.2L4 10l5.2-1.8z"/><path d="M15.5 18.5l2 2 4-4.5"/>',
    "tower": '<path d="M8.5 21l1.8-11h3.4l1.8 11M6.5 10h11l-1.5-5h-8zM12 2v3M9.6 15.5h4.8M4 21h16"/>',
    "dice": '<rect x="3" y="3" width="18" height="18" rx="4"/><circle cx="8" cy="8" r="1.2" fill="currentColor"/><circle cx="16" cy="8" r="1.2" fill="currentColor"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/><circle cx="8" cy="16" r="1.2" fill="currentColor"/><circle cx="16" cy="16" r="1.2" fill="currentColor"/>',
    "server": '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01M11 7.5h6M11 16.5h6"/>',
    "trophy": '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4.5M16 6h3a3 3 0 0 1-3 4.5M12 13v4M8 21h8M9.5 17h5"/>',
    "wallet": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M3 11h18M16 15.5h2M6 7l9.5-3.5L17 7"/>',
    "school": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.2 9 2.2 12 0v-5M22 9v5"/>',
    "scale": '<path d="M12 3v17M7 20h10M4 7h16M4 7l-2.5 6a3 3 0 0 0 5 0zM20 7l-2.5 6a3 3 0 0 0 5 0z"/>',
    "check": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "gamepad": '<path d="M7 7h10a5 5 0 0 1 4.9 6l-.6 3a2.5 2.5 0 0 1-4.3 1.2L15 15H9l-2 2.2A2.5 2.5 0 0 1 2.7 16l-.6-3A5 5 0 0 1 7 7z"/><path d="M7 10v3M5.5 11.5h3M16 10.5h.01M18 12.5h.01"/>',
    "book": '<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h11M9 8h6"/>',
    "frontier": '<path d="M3 3v18h18"/><path d="M6 18c2-6.5 6-10.5 13-11.5"/><circle cx="11" cy="11" r="1.3" fill="currentColor"/><circle cx="9" cy="15" r="1" fill="currentColor"/><circle cx="14" cy="13" r="1" fill="currentColor"/>',
    "graph": '<circle cx="5" cy="12" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="19" cy="19" r="2"/><circle cx="12" cy="12" r="2"/><path d="M7 12h3M13.5 10.5l4-4M13.5 13.5l4 4"/>',
    "tree": '<circle cx="12" cy="5" r="2.5"/><circle cx="6" cy="19" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="M12 7.5V12M6 16.5V12h12v4.5"/>',
    "external": '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7.5l9 6 9-6"/>',
    "download": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "github": '<path d="M9 19c-4 1.3-4-2-6-2.5m12 5v-3.5a3 3 0 0 0-.9-2.4c3-.3 6-1.5 6-6.6a5.2 5.2 0 0 0-1.4-3.6 4.8 4.8 0 0 0-.1-3.6s-1.1-.3-3.7 1.4a12.6 12.6 0 0 0-6.6 0C5.7 1.5 4.6 1.8 4.6 1.8a4.8 4.8 0 0 0-.1 3.6A5.2 5.2 0 0 0 3 9c0 5 3 6.3 6 6.6a3 3 0 0 0-.9 2.4V21.5"/>',
    "linkedin": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10.5V17M8 7.5h.01M12 17v-6.5M12 13.5c0-2 1.2-3 2.7-3s2.3 1 2.3 3V17"/>',
    "cap": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.2 9 2.2 12 0v-5"/>',
}

MORE_ICONS = {
    "p-worldcup": "trophy", "p-cartera": "wallet", "p-pisa": "school", "p-smi": "scale",
    "p-statguard": "check", "p-games": "gamepad", "p-stylo": "book", "p-markowitz": "frontier",
    "p-datapipe": "graph", "p-family": "tree",
}


def icon(name: str, cls: str = "ico") -> str:
    return (
        f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
    )


# ---------------------------------------------------------------- helpers


def tx(value, lang):
    """Pick the language from a T() dict; plain strings pass through."""
    if isinstance(value, dict) and "en" in value:
        return value[lang]
    return value


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def strip_tags(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s)


def first_sentence(s: str) -> str:
    s = strip_tags(s)
    m = re.match(r"(.+?[^A-Z\s][.!?])(\s|$)", s)
    return m.group(1) if m else s


def hover_text(s: str, written: bool) -> str:
    """A written hover line is used whole; otherwise the first sentence."""
    return strip_tags(s) if written else first_sentence(s)


def month_label(ym: str, lang: str) -> str:
    y, m = ym.split("-")
    return f"{MONTHS[lang][int(m) - 1]} {y}"


def span_label(a: dict, lang: str) -> str:
    start = month_label(a["start"], lang)
    if a["end"] is None:
        return f"{start} – {tx(C.UI['present'], lang)}"
    if a["end"] == a["start"]:
        return start
    return f"{start} – {month_label(a['end'], lang)}"


def work_projects(job: dict) -> list[dict]:
    return ([job["lead"]] if job.get("lead") else []) + job["projects"]


# ---------------------------------------------------------------- atlas


def atlas_items(lang: str) -> list[dict]:
    items = []
    for job in C.WORK:
        for p in work_projects(job):
            text = p.get("hover") or p.get("summary") or job["intro"]
            items.append({
                "id": p["id"], "title": tx(p["title"], lang), "kind": "work",
                "org": job["org"], "text": hover_text(tx(text, lang), "hover" in p),
                "tags": p["tags"], **p["atlas"],
            })
    e = C.EDUCATION
    items.append({
        "id": "education", "title": tx(e["degree"], lang), "kind": "study",
        "org": tx(e["school"], lang), "text": first_sentence(tx(e["thesis"], lang)),
        "tags": ["forecast", "ml"], **e["atlas"],
    })
    for p in C.FEATURED:
        items.append({
            "id": p["id"], "title": tx(p["title"], lang), "kind": "personal", "org": None,
            "text": hover_text(tx(p.get("hover") or p["summary"], lang), "hover" in p),
            "tags": p["tags"], **p["atlas"],
        })
    for p in C.MORE:
        items.append({
            "id": p["id"], "title": tx(p["title"], lang), "kind": "personal", "org": None,
            "text": first_sentence(tx(p["text"], lang)), "tags": p["tags"], **p["atlas"],
        })
    return items


# Piecewise time scale: the axis stretches where the work is dense.
SCALE = [((2021, 7), 0.0), ((2025, 1), 0.17), ((2026, 1), 0.34), ((2027, 1), 1.0)]


def months_since(y: int, m: float) -> float:
    return y * 12 + (m - 1)


def frac(y: int, m: float) -> float:
    t = months_since(y, m)
    for (a, fa), (b, fb) in zip(SCALE, SCALE[1:]):
        ta, tb = months_since(*a), months_since(*b)
        if t <= tb:
            return fa + (fb - fa) * (t - ta) / (tb - ta)
    return 1.0


def ym_frac(ym: str, edge: str = "start") -> float:
    """Start of the month for starts, end of the month for ends."""
    y, m = map(int, ym.split("-"))
    return frac(y, m + (0.0 if edge == "start" else 1.0))


def render_atlas(lang: str, compact: bool = False):
    ui = C.UI
    items = atlas_items(lang)
    if compact:  # phone layout: lane names sit above each lane
        W, L, R, TOP, ROW, PAD, LABEL_H = 400, 6, 10, 30, 14, 7, 18
        radius = {1: 3.2, 2: 4.4, 3: 5.8}
    else:  # lane names live in a left gutter, clear of the data
        W, L, R, TOP, ROW, PAD, LABEL_H = 1160, 196, 22, 38, 22, 12, 0
        radius = {1: 4.5, 2: 6.5, 3: 8.5}
    PW = W - L - R
    now_f = frac(NOW.year, NOW.month + NOW.day / 31)
    X = lambda f: L + f * PW  # noqa: E731

    lanes = list(ui["lanes"].keys())
    layout, lane_rows = {}, {}
    for lane in lanes:
        rows: list[list[tuple[float, float]]] = []
        for it in sorted((i for i in items if i["lane"] == lane), key=lambda i: (i["start"], -i["size"])):
            r = radius[it["size"]]
            x0 = X(ym_frac(it["start"])) + r
            x1 = X(now_f) if it["end"] is None else min(X(ym_frac(it["end"], "end")), X(now_f))
            x1 = max(x1, x0)
            gap = 4 if compact else 7
            span = (x0 - r - gap, x1 + gap)
            for ri, row in enumerate(rows):
                if all(span[1] < a or span[0] > b for a, b in row):
                    row.append(span)
                    break
            else:
                rows.append([span])
                ri = len(rows) - 1
            layout[it["id"]] = (x0, x1, r, ri)
        lane_rows[lane] = max(1, len(rows))

    lane_y, y = {}, TOP
    for lane in lanes:
        h = LABEL_H + lane_rows[lane] * ROW + PAD * 2
        lane_y[lane] = (y, h)
        y += h
    plot_bottom = y
    H = plot_bottom + (38 if compact else 44)

    out = [f'<svg class="atlas-svg {"compact" if compact else "wide"}" viewBox="0 0 {W} {H}" role="group" aria-labelledby="atlas-title">']
    # Lane backgrounds and names
    for i, lane in enumerate(lanes):
        ly, lh = lane_y[lane]
        if i % 2 == 0:
            out.append(f'<rect class="lane-bg" x="0" y="{ly}" width="{W}" height="{lh}"/>')
        name = esc(tx(ui["lanes"][lane], lang))
        if compact:
            out.append(f'<text class="lane-label" x="{L}" y="{ly + 14}">{name}</text>')
        else:
            out.append(f'<text class="lane-label" x="18" y="{ly + lh / 2 + 4.5:.1f}">{name}</text>')
    # Renault band
    rx0, rx1 = X(frac(2026, 1)), X(now_f)
    out.append(f'<rect class="band" x="{rx0:.1f}" y="{TOP - 24}" width="{rx1 - rx0:.1f}" height="{plot_bottom - TOP + 24}"/>')
    out.append(f'<text class="band-label" x="{rx0 + 8:.1f}" y="{TOP - 9}">Renault Group</text>')
    if not compact:
        out.append(f'<line class="gutter" x1="{L - 14}" x2="{L - 14}" y1="{TOP}" y2="{plot_bottom}"/>')
    # Axis: years before 2026, months in 2026
    ay = plot_bottom + (14 if compact else 18)
    years = (2022, 2023, 2024, 2025, 2026)
    for yr in years:
        x = X(frac(yr, 1))
        out.append(f'<line class="tick" x1="{x:.1f}" x2="{x:.1f}" y1="{TOP}" y2="{plot_bottom + 5}"/>')
        if not compact or yr in (2022, 2025, 2026):
            out.append(f'<text class="axis-label year" x="{x + 3:.1f}" y="{ay + (13 if compact else 17)}">{yr}</text>')
    letters = tx(ui["months"], lang)
    for mth in range(1, 13):
        x = X(frac(2026, mth + 0.5))
        out.append(f'<text class="axis-label month" x="{x:.1f}" y="{ay}" text-anchor="middle">{letters[mth - 1]}</text>')
    for yr in (2025, 2026):  # scale-break marks
        x = X(frac(yr, 1))
        out.append(f'<path class="break" d="M{x - 6:.1f},{plot_bottom + 9} l4,-8 M{x - 1:.1f},{plot_bottom + 9} l4,-8"><title>{esc(tx(ui["atlas_break"], lang))}</title></path>')
    nx = X(now_f)
    out.append(f'<line class="now" x1="{nx:.1f}" x2="{nx:.1f}" y1="{TOP - 24}" y2="{plot_bottom}"/>')
    out.append(f'<text class="now-label" x="{nx - 5:.1f}" y="{TOP - 9}" text-anchor="end">{esc(tx(ui["atlas_now"], lang))}</text>')
    # Marks, in chronological order for the load animation
    for n, it in enumerate(sorted(items, key=lambda i: i["start"])):
        x0, x1, r, ri = layout[it["id"]]
        ly, _ = lane_y[it["lane"]]
        cy = ly + LABEL_H + PAD + ri * ROW + ROW / 2
        meta = span_label(it, lang)
        if it["org"]:
            meta = f'{it["org"]}, {meta}'
        label = f'{it["title"]}. {meta}'
        out.append(
            f'<a class="mark k-{it["kind"]}" href="#{it["id"]}" style="--d:{n * 22}ms" '
            f'data-tags="{" ".join(it["tags"])}" data-title="{esc(it["title"])}" '
            f'data-meta="{esc(meta)}" data-text="{esc(it["text"])}" aria-label="{esc(label)}">'
        )
        if x1 - x0 > 1:
            out.append(f'<line class="span{" open" if it["end"] is None else ""}" x1="{x0:.1f}" x2="{x1:.1f}" y1="{cy:.1f}" y2="{cy:.1f}"/>')
            if it["end"] is not None:
                out.append(f'<line class="cap" x1="{x1:.1f}" x2="{x1:.1f}" y1="{cy - 4:.1f}" y2="{cy + 4:.1f}"/>')
        out.append(f'<circle class="hit" cx="{x0:.1f}" cy="{cy:.1f}" r="{max(r + 5, 9) if compact else max(r + 6, 11)}"/>')
        out.append(f'<circle class="dot" cx="{x0:.1f}" cy="{cy:.1f}" r="{r}"/>')
        out.append("</a>")
    out.append("</svg>")
    return "\n".join(out), len(items)


# ---------------------------------------------------------------- key numbers


def chart_waffle(t: dict, lang: str) -> str:
    cols, cell = 16, 15
    rows = math.ceil(t["n"] / cols)
    dots = []
    for i in range(t["n"]):
        cx, cy = (i % cols) * cell + cell / 2, (i // cols) * cell + cell / 2
        dots.append(f'<circle class="{"on" if i < t["hit"] else "off"}" cx="{cx}" cy="{cy}" r="5"/>')
    return f'<svg class="chart" viewBox="0 0 {cols * cell} {rows * cell}" aria-hidden="true">{"".join(dots)}</svg>'


def chart_shrink(t: dict, lang: str) -> str:
    w, L = 240, 96
    a = w * t["pct"] / 100
    return (
        f'<svg class="chart" viewBox="0 0 {w + L} 56" aria-hidden="true">'
        f'<rect class="off" x="{L}" y="4" width="{w}" height="18" rx="3"/>'
        f'<rect class="on" x="{L}" y="34" width="{a:.1f}" height="18" rx="3"/>'
        f'<text class="c-lbl" x="{L - 10}" y="19" text-anchor="end">{esc(tx(WORDS["before"], lang))}</text>'
        f'<text class="c-lbl" x="{L - 10}" y="49" text-anchor="end">{esc(tx(WORDS["after"], lang))}</text>'
        f'</svg>'
    )


def chart_ring(t: dict, lang: str) -> str:
    r = 34
    c = 2 * math.pi * r
    on = c * t["pct"] / 100
    return (
        f'<svg class="chart ring" viewBox="0 0 90 90" aria-hidden="true">'
        f'<circle class="off-ring" cx="45" cy="45" r="{r}"/>'
        f'<circle class="on-ring" cx="45" cy="45" r="{r}" stroke-dasharray="{on:.1f} {c:.1f}" transform="rotate(-90 45 45)"/>'
        f'<path class="arrow" d="M34 52l11-14 11 14" />'
        f'</svg>'
    )


def chart_funnel(t: dict, lang: str) -> str:
    cols, cell, n, keep = 29, 9, 145, 12
    picks = {round(i * (n - 1) / (keep - 1) * 0.97 + 2) % n for i in range(keep)}
    while len(picks) < keep:
        picks.add(len(picks) * 11 % n)
    dots = []
    for i in range(n):
        cx, cy = (i % cols) * cell + cell / 2, (i // cols) * cell + cell / 2
        dots.append(f'<circle class="{"on" if i in picks else "off"}" cx="{cx}" cy="{cy}" r="{3.4 if i in picks else 2.4}"/>')
    return f'<svg class="chart" viewBox="0 0 {cols * cell} {5 * cell}" aria-hidden="true">{"".join(dots)}</svg>'


def chart_bars(t: dict, lang: str) -> str:
    n, bw, gap, h = t["n"], 2.4, 1.2, 46
    bars = []
    for i in range(n):  # a deterministic spread of test statistics
        v = abs(math.sin(i * 12.9898) * 43758.5453) % 1
        bh = 6 + (h - 6) * (v ** 1.7)
        cls = "on" if bh > h * 0.62 else "off"
        bars.append(f'<rect class="{cls}" x="{i * (bw + gap):.1f}" y="{h - bh:.1f}" width="{bw}" height="{bh:.1f}" rx="1"/>')
    return f'<svg class="chart" viewBox="0 0 {n * (bw + gap):.1f} {h}" aria-hidden="true">{"".join(bars)}</svg>'


def chart_streams(t: dict, lang: str) -> str:
    srcs = 7
    out = ['<svg class="chart" viewBox="0 0 520 150" aria-hidden="true">']
    for i in range(srcs):
        y = 12 + i * 18
        out.append(f'<path class="stream" d="M14 {y} C 120 {y}, 150 66, 236 66"/>')
        out.append(f'<circle class="src" cx="10" cy="{y}" r="4.5"/>')
    gx, gy, cw, ch, cols, rows = 248, 14, 13, 13, 20, 8
    for r in range(rows):
        for c in range(cols):
            op = 0.35 + 0.65 * (abs(math.sin((r * 31 + c * 17) * 1.7)) % 1)
            out.append(f'<rect class="cell" x="{gx + c * cw}" y="{gy + r * ch}" width="{cw - 3}" height="{ch - 3}" rx="1.5" style="opacity:{op:.2f}"/>')
    out.append(f'<text class="c-lbl" x="{gx}" y="{gy + rows * ch + 12}">{esc(tx(WORDS["variables"], lang))}</text>')
    out.append(f'<text class="c-lbl" x="10" y="{12 + srcs * 18 + 4}">{esc(tx(WORDS["sources"], lang))}</text>')
    out.append("</svg>")
    return "".join(out)


# Shape of a drawdown episode (0 = at the peak, 1 = the deepest point).
DD_SHAPE = [0, .06, .14, .05, 0, .1, .24, .12, .02, .18, .46, .78, 1, .9, .7, .46, .28, .14, .05, 0, .08, .16, .06, 0]


def chart_drawdown(t: dict, lang: str) -> str:
    w, top, depth, gut = 168, 6, 88, 62
    step = w / (len(DD_SHAPE) - 1)
    before, after = t["before"], t["after"]
    ratio = after / before

    def area(scale: float) -> str:
        pts = " ".join(f"L{i * step:.1f} {top + v * depth * scale:.1f}" for i, v in enumerate(DD_SHAPE))
        return f"M0 {top} {pts} L{w} {top} Z"

    worst = max(range(len(DD_SHAPE)), key=lambda i: DD_SHAPE[i]) * step
    y_b, y_a = top + depth, top + depth * ratio
    pct = tx(T("{v}%", "{v} %", "{v}%"), lang)
    return (
        f'<svg class="chart" viewBox="0 0 {w + gut} {top + depth + 4}" aria-hidden="true">'
        f'<path class="off" d="{area(1)}"/>'
        f'<path class="on" d="{area(ratio)}"/>'
        f'<line class="base" x1="0" x2="{w}" y1="{top}" y2="{top}"/>'
        f'<line class="guide" x1="{worst:.1f}" x2="{w + 6}" y1="{y_b:.1f}" y2="{y_b:.1f}"/>'
        f'<line class="guide on-guide" x1="{worst:.1f}" x2="{w + 6}" y1="{y_a:.1f}" y2="{y_a:.1f}"/>'
        f'<text class="c-lbl" x="{w + 10}" y="{y_b + 5:.1f}">{esc(pct.format(v=f"−{before}"))}</text>'
        f'<text class="c-lbl on-lbl" x="{w + 10}" y="{y_a + 5:.1f}">{esc(pct.format(v=f"−{after}"))}</text>'
        f'</svg>'
    )


CHARTS = {"waffle": chart_waffle, "shrink": chart_shrink, "ring": chart_ring,
          "funnel": chart_funnel, "dots": chart_bars, "streams": chart_streams,
          "drawdown": chart_drawdown}


def render_numbers(lang: str) -> str:
    tiles = []
    for t in C.NUMBERS:
        tiles.append(
            f'<div class="num{" wide" if t.get("wide") else ""} c-{t["chart"]}">'
            f'<div class="num-chart">{CHARTS[t["chart"]](t, lang)}</div>'
            f'<p class="num-value">{esc(tx(t["value"], lang))}</p>'
            f'<p class="num-label">{esc(tx(t["label"], lang))}</p>'
            f'<p class="num-source">{esc(t["source"])}</p></div>'
        )
    return f'<div class="nums">{"".join(tiles)}</div>'


# ---------------------------------------------------------------- work


def tags_line(tags: list[str], lang: str) -> str:
    items = "".join(f"<li>{esc(tx(C.TECHNIQUES[t], lang))}</li>" for t in tags)
    return f'<ul class="tags" aria-label="{esc(tx(C.UI["techniques"], lang))}">{items}</ul>'


def render_lead(p: dict, lang: str) -> str:
    ui = C.UI
    bullets = "".join(f"<li>{tx(b, lang)}</li>" for b in p["bullets"])
    steps = "".join(
        f'<li><span class="step-name">{esc(tx(a, lang))}</span><span class="step-text">{esc(tx(b, lang))}</span></li>'
        for a, b in p["pipeline"]
    )
    modules = "".join(
        f'<li>{icon(k)}<span class="mod-name">{esc(tx(name, lang))}</span><span class="mod-text">{esc(tx(desc, lang))}</span></li>'
        for k, name, desc in p["modules"]
    )
    return (
        f'<article class="lead" id="{p["id"]}">'
        f'<div class="lead-head"><div class="lead-title">'
        f'<h4>{esc(tx(p["title"], lang))}</h4><p class="kicker">{esc(tx(p["kicker"], lang))}</p></div>'
        f'<p class="when">{esc(span_label(p["atlas"], lang))}</p></div>'
        f'<p class="lead-summary">{tx(p["summary"], lang)}</p>'
        f'<ol class="pipeline" aria-label="{esc(tx(ui["pipeline"], lang))}">{steps}</ol>'
        f'<ul class="lead-bullets">{bullets}</ul>'
        f'<h5 class="mini">{esc(tx(ui["modules"], lang))}</h5>'
        f'<ul class="modules">{modules}</ul>'
        f'<p class="stack">{esc(p["stack"])}</p>'
        f'</article>'
    )


def render_work(lang: str) -> str:
    ui = C.UI
    parts = []
    for job in C.WORK:
        org_long = f'<p class="org-long">{esc(tx(job["org_long"], lang))}</p>' if job.get("org_long") else ""
        head = (
            f'<header class="job-head"><div class="job-id"><h3>{esc(job["org"])}</h3>{org_long}</div>'
            f'<div class="job-meta"><p class="role">{esc(tx(job["role"], lang))}</p>'
            f'<p class="when">{esc(tx(job["dates"], lang))}<br>{esc(tx(job["place"], lang))}</p></div>'
            f'<p class="job-intro">{tx(job["intro"], lang)}</p></header>'
        )
        body = []
        if job.get("lead"):
            body.append(render_lead(job["lead"], lang))
        cards = []
        for p in job["projects"]:
            bullets = "".join(f"<li>{tx(b, lang)}</li>" for b in p["bullets"])
            summary = f'<p>{tx(p["summary"], lang)}</p>' if p["summary"] else ""
            facts = ""
            if p.get("facts"):
                facts = '<dl class="facts">' + "".join(
                    f'<div><dt>{esc(tx(v, lang))}</dt><dd>{esc(tx(k, lang))}</dd></div>' for v, k in p["facts"]
                ) + "</dl>"
            thesis = ""
            if p["id"] == "itacyl-vole":
                thesis = f'<p class="links"><a class="btn ghost" href="{C.TFG_URL}" rel="noopener">{icon("external")}{esc(tx(ui["thesis_link"], lang))}</a></p>'
            cls = "study-card" if facts else "card"
            cards.append(
                f'<article class="{cls}" id="{p["id"]}">'
                f'<div class="card-head"><h4>{esc(tx(p["title"], lang))}</h4>'
                f'<p class="when">{esc(span_label(p["atlas"], lang))}</p></div>'
                f'{facts}{summary}<ul class="bul">{bullets}</ul>{tags_line(p["tags"], lang)}{thesis}</article>'
            )
        grid_cls = "job-cards" if len(cards) > 1 else "job-single"
        body.append(f'<div class="{grid_cls}">{"".join(cards)}</div>')
        parts.append(f'<div class="job" id="{job["id"]}">{head}{"".join(body)}</div>')
    return "".join(parts)


# ---------------------------------------------------------------- projects


def project_icon(p: dict, prefix: str) -> str:
    ic = p["icon"]
    if ic.startswith("glyph:"):
        return f'<span class="app-ico glyph">{icon(ic[6:])}</span>'
    return f'<span class="app-ico"><img src="{prefix}assets/icons/{ic}" alt="" width="44" height="44"></span>'


ATALAYA = {
    "h_sources": T("Sources", "Fuentes", "Fonti"),
    "h_store": T("Store", "Almacén", "Archivio"),
    "h_signals": T("Signals", "Señales", "Segnali"),
    "h_decision": T("Decision", "Decisión", "Decisione"),
    "sources": [T("SEC filings", "Filings SEC", "Filing SEC"), T("Prices", "Precios", "Prezzi"),
                T("Macro", "Macro", "Macro"), T("Short interest", "Posiciones cortas", "Posizioni corte")],
    "store": T("Point-in-time", "Point-in-time", "Point-in-time"),
    "store_sub": [T("event time", "fecha del hecho", "data dell'evento"),
                  T("published", "publicación", "pubblicazione"),
                  T("ingested", "ingesta", "acquisizione")],
    "signals": [T("Insider trades", "Insiders", "Insider"), T("Earnings tone", "Tono de resultados", "Tono dei risultati"),
                T("Fundamentals", "Fundamentales", "Fondamentali"), T("Macro regime", "Régimen macro", "Regime macro"),
                T("Filing events", "Eventos SEC", "Eventi SEC"), T("Reports", "Informes", "Report"),
                T("Short interest", "Cortos", "Corte")],
    "decision": [T("Fusion", "Fusión", "Fusione"), T("Portfolio and risk", "Cartera y riesgo", "Portafoglio e rischio"),
                 T("Monthly plan", "Plan mensual", "Piano mensile")],
}


def atalaya_diagram(lang: str) -> str:
    A = ATALAYA
    o = ['<svg class="diagram" viewBox="0 0 800 470" role="img" aria-label="Atalaya">']
    heads = [(20, "h_sources"), (230, "h_store"), (410, "h_signals"), (620, "h_decision")]
    for x, k in heads:
        o.append(f'<text class="d-head" x="{x}" y="38">{esc(tx(A[k], lang))}</text>')
    # sources
    sy = [118, 178, 238, 298]
    for y, s in zip(sy, A["sources"]):
        o.append(f'<rect class="d-pill" x="20" y="{y}" width="160" height="40" rx="20"/>')
        o.append(f'<text class="d-txt" x="100" y="{y + 25.5}" text-anchor="middle">{esc(tx(s, lang))}</text>')
        o.append(f'<path class="d-link" d="M180 {y + 20} C 205 {y + 20}, 205 238, 230 238"/>')
    # store
    o.append('<rect class="d-store" x="230" y="96" width="140" height="284" rx="14"/>')
    o.append(f'<text class="d-txt strong" x="300" y="200" text-anchor="middle">{esc(tx(A["store"], lang))}</text>')
    for i, s in enumerate(A["store_sub"]):
        o.append(f'<text class="d-sub" x="300" y="{232 + i * 22}" text-anchor="middle">{esc(tx(s, lang))}</text>')
    # signals
    for i, s in enumerate(A["signals"]):
        y = 62 + i * 52
        o.append(f'<path class="d-link" d="M370 238 C 390 238, 390 {y + 19}, 410 {y + 19}"/>')
        o.append(f'<rect class="d-pill sig" x="410" y="{y}" width="180" height="38" rx="19"/>')
        o.append(f'<text class="d-txt" x="500" y="{y + 24.5}" text-anchor="middle">{esc(tx(s, lang))}</text>')
        o.append(f'<path class="d-link" d="M590 {y + 19} C 605 {y + 19}, 605 140, 620 140"/>')
    # decision
    dy = [110, 210, 310]
    for i, (y, s) in enumerate(zip(dy, A["decision"])):
        o.append(f'<rect class="d-dec" x="620" y="{y}" width="166" height="60" rx="12"/>')
        o.append(f'<text class="d-txt strong" x="703" y="{y + 36}" text-anchor="middle">{esc(tx(s, lang))}</text>')
        if i < 2:
            o.append(f'<path class="d-arrow" d="M703 {y + 62} V {y + 96} M697 {y + 90} l6 6 6-6"/>')
    o.append("</svg>")
    return "".join(o)


def media(p: dict, prefix: str, lang: str, big: bool) -> str:
    shot = p["shot"]
    url = ""
    if p["links"]:
        url = p["links"][0][2]
    bar = (
        '<div class="frame-bar" aria-hidden="true"><i></i><i></i><i></i>'
        + (f'<span class="frame-url">{esc(url)}</span>' if url else "")
        + "</div>"
    )
    if shot.startswith("diagram:"):
        inner = atalaya_diagram(lang)
        return f'<div class="frame dark">{bar}<div class="frame-body">{inner}</div></div>'
    src = f"{prefix}assets/shots/{shot}"
    sizes = "(min-width: 1000px) 640px, 100vw" if big else "(min-width: 1000px) 400px, 100vw"
    title = tx(p["title"], lang)
    return (
        f'<a class="frame" href="{src}.webp" aria-label="{esc(tx(C.UI["enlarge"], lang))}: {esc(title)}">{bar}'
        f'<img src="{src}-800.webp" srcset="{src}-800.webp 800w, {src}.webp 1600w" sizes="{sizes}" '
        f'width="1600" height="1000" loading="lazy" decoding="async" alt="{esc(title)}"></a>'
    )


def project_links(p: dict, lang: str) -> str:
    ui = C.UI
    out = []
    for kind, url, label in p["links"]:
        if kind == "case":  # a page on this site, relative to each language's root
            out.append(f'<a class="btn primary" href="{url}">{icon("doc")}{esc(tx(ui[kind], lang))}</a>')
            continue
        out.append(f'<a class="btn" href="{url}" rel="noopener">{icon("external")}{esc(tx(ui[kind], lang))} {esc(label)}</a>')
    if p.get("private"):
        out.append(f'<span class="badge">{icon("lock")}{esc(tx(ui["private"], lang))}</span>')
    return f'<div class="links">{"".join(out)}</div>' if out else ""


def render_featured(lang: str, prefix: str) -> str:
    big, cards = [], []
    for p in C.FEATURED:
        bullets = "".join(f"<li>{tx(b, lang)}</li>" for b in p["bullets"])
        head = (
            f'<div class="app-head">{project_icon(p, prefix)}<div>'
            f'<h3>{esc(tx(p["title"], lang))}</h3><p class="kicker">{esc(tx(p["kicker"], lang))}</p></div></div>'
        )
        stack = f'<p class="stack">{esc(p["stack"])}</p>' if p.get("stack") else ""
        when = f'<p class="when">{esc(span_label(p["atlas"], lang))}</p>'
        if p["size"] == "big":
            big.append(
                f'<article class="feat" id="{p["id"]}"><div class="feat-media">{media(p, prefix, lang, True)}</div>'
                f'<div class="feat-body">{head}<p class="summary">{tx(p["summary"], lang)}</p>'
                f'<ul class="bul">{bullets}</ul>{stack}<div class="feat-foot">{project_links(p, lang)}{when}</div></div></article>'
            )
        else:
            cards.append(
                f'<article class="pcard" id="{p["id"]}">{media(p, prefix, lang, False)}'
                f'<div class="pcard-body">{head}<p class="summary">{tx(p["summary"], lang)}</p>'
                f'<ul class="bul">{bullets}</ul>{stack}<div class="feat-foot">{project_links(p, lang)}{when}</div></div></article>'
            )
    return f'<div class="feats">{"".join(big)}</div><div class="pcards">{"".join(cards)}</div>'


def main_link(link):
    """MORE entries hold one URL or a list of (label, url); the first is the main one."""
    return link[0][1] if isinstance(link, list) else link


def render_more(lang: str) -> str:
    ui = C.UI
    out = []
    for p in C.MORE:
        links = p["link"] if isinstance(p["link"], list) else ([(ui["code"], p["link"])] if p["link"] else [])
        link = "".join(
            f'<a class="more-link" href="{url}" rel="noopener">{icon("github")}{esc(tx(label, lang))}</a>'
            for label, url in links
        )
        if link:
            link = f'<p class="more-links">{link}</p>'

        out.append(
            f'<li id="{p["id"]}"><span class="more-ico">{icon(MORE_ICONS[p["id"]])}</span>'
            f'<div><h4>{esc(tx(p["title"], lang))}</h4><p>{tx(p["text"], lang)}</p>{link}</div></li>'
        )
    return f'<ul class="more">{"".join(out)}</ul>'


def render_how(lang: str) -> str:
    return "".join(
        f'<div class="habit">{icon(h["icon"])}<h3>{esc(tx(h["title"], lang))}</h3><p>{tx(h["text"], lang)}</p></div>'
        for h in C.HOW
    )


def render_background(lang: str) -> str:
    ui, e = C.UI, C.EDUCATION
    langs = "".join(
        f'<li><span class="l-name">{esc(tx(a, lang))}</span><span class="l-level">{esc(tx(b, lang))}</span>'
        f'<span class="meter" aria-hidden="true">{"".join("<i class=on></i>" if i < n else "<i></i>" for i in range(5))}</span></li>'
        for a, b, n in C.LANGUAGES
    )
    training = "".join(
        f'<li>{f"<a href={chr(34)}{u}{chr(34)} rel=noopener>{esc(name)}</a>" if u else esc(name)}<span class="by">{esc(tx(by, lang))}</span></li>'
        for name, by, u in C.TRAINING
    )
    tools = "".join(f"<div><dt>{esc(tx(a, lang))}</dt><dd>{esc(b)}</dd></div>" for a, b in C.TOOLBOX)
    return (
        f'<div class="bg-grid">'
        f'<div class="edu" id="education">{icon("cap")}<h3>{esc(tx(e["degree"], lang))}</h3>'
        f'<p class="when">{esc(tx(e["school"], lang))}, {e["dates"]}</p>'
        f'<p>{esc(tx(e["thesis"], lang))}</p>'
        f'<p class="grade">{esc(tx(e["grade"], lang))}</p>'
        f'<p class="links"><a class="btn ghost" href="{C.TFG_URL}" rel="noopener">{icon("external")}{esc(tx(ui["thesis_link"], lang))}</a></p></div>'
        f'<div class="bg-side"><h3>{esc(tx(ui["languages"], lang))}</h3><ul class="langs">{langs}</ul>'
        f'<h3>{esc(tx(ui["training"], lang))}</h3><ul class="training">{training}</ul></div>'
        f'</div><div class="toolbox"><h3>{esc(tx(ui["toolbox"], lang))}</h3><dl>{tools}</dl></div>'
    )


# ---------------------------------------------------------------- page


def page(lang: str) -> str:
    ui = C.UI
    p = "../" if PATHS[lang] else ""
    nav = ui["nav"]
    atlas_svg, n_items = render_atlas(lang)
    atlas_svg_compact, _ = render_atlas(lang, compact=True)
    alternates = "".join(
        f'<link rel="alternate" hreflang="{l}" href="{C.SITE_URL}{PATHS[l]}">' for l in LANGS
    ) + f'<link rel="alternate" hreflang="x-default" href="{C.SITE_URL}">'
    switch = "".join(
        f'<a href="{p}{PATHS[l]}" hreflang="{l}" lang="{l}"'
        + (' aria-current="true"' if l == lang else "")
        + f' title="{esc(ui["lang_name"][l])}">{l.upper()}</a>'
        for l in LANGS
    )
    chips = f'<button type="button" class="chip" aria-pressed="true" data-tag="">{esc(tx(ui["atlas_all"], lang))}</button>' + "".join(
        f'<button type="button" class="chip" aria-pressed="false" data-tag="{k}">{esc(tx(v, lang))}</button>'
        for k, v in C.TECHNIQUES.items()
    )
    legend = "".join(
        f'<span class="legend-item k-{k}"><i></i>{esc(tx(ui["kind"][k], lang))}</span>'
        for k in ("work", "study", "personal")
    )
    title = tx(ui["title"], lang)
    desc = tx(ui["description"], lang)
    count_tpl = tx(ui["atlas_count"], lang)
    navlinks = "".join(f'<a href="#{k}">{esc(tx(v, lang))}</a>' for k, v in nav.items())
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{C.SITE_URL}{PATHS[lang]}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:url" content="{C.SITE_URL}{PATHS[lang]}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{C.SITE_URL}og-image.png">
<meta property="og:locale" content="{ {'en': 'en_GB', 'es': 'es_ES', 'it': 'it_IT'}[lang] }">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F3F4F7">
<link rel="icon" href="{p}assets/favicon.svg?v=2" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="alternate" type="application/json" href="{p}resume.json" title="JSON Resume">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/site.css">
<script async src="https://plausible.io/js/pa-iPAoh3LnvLt3bFqvnuwO1.js"></script>
<script>window.plausible=window.plausible||function(){{(plausible.q=plausible.q||[]).push(arguments)}},plausible.init=plausible.init||function(i){{plausible.o=i||{{}}}};plausible.init()</script>
<script defer src="{p}assets/site.js"></script>
</head>
<body>
<a class="skip" href="#main">{esc(tx(ui["skip"], lang))}</a>
<header class="top">
  <div class="wrap top-inner">
    <a class="brand" href="#top" aria-label="Alex Cugnod Segovia"><img src="{p}assets/favicon.svg?v=2" alt="" width="26" height="26"><span>Alex Cugnod</span></a>
    <nav class="nav" aria-label="{esc(tx(nav['work'], lang))}">{navlinks}</nav>
    <div class="switch">{switch}</div>
  </div>
</header>

<main id="main">
<section class="hero" id="top">
  <div class="wrap hero-grid">
    <div class="hero-text">
      <h1>Alex Cugnod Segovia</h1>
      <p class="hero-role">{esc(tx(ui["hero_role"], lang))}</p>
      <p class="hero-lead">{tx(ui["hero_lead"], lang)}</p>
    </div>
    <div class="hero-side">
      <a class="btn primary" href="mailto:{C.EMAIL}">{icon("mail")}{esc(tx(ui["email_me"], lang))}</a>
      <a class="btn" href="{p}{C.CV_PDF[lang]}" download>{icon("download")}{esc(tx(ui["cv"], lang))}</a>
      <div class="hero-social">
        <a href="{C.LINKEDIN}" rel="noopener">{icon("linkedin")}LinkedIn</a>
        <a href="{C.GITHUB}" rel="noopener">{icon("github")}GitHub</a>
      </div>
      <p class="hero-place">{esc(tx(ui["hero_place"], lang))}</p>
    </div>
  </div>
  <div class="wrap">
    <figure class="atlas" data-count-template="{esc(count_tpl)}">
      <div class="atlas-head">
        <h2 id="atlas-title">{esc(tx(ui["atlas_title"], lang))}</h2>
        <div class="legend">{legend}</div>
      </div>
      <div class="atlas-scroll">
{atlas_svg}
{atlas_svg_compact}
      </div>
      <div class="readout" aria-live="polite">
        <p class="readout-default">{esc(tx(ui["atlas_caption"], lang))}</p>
      </div>
      <div class="chips" role="group" aria-label="{esc(tx(ui["techniques"], lang))}">
        {chips}
        <span class="chip-count" aria-live="polite">{esc(count_tpl.format(n=n_items))}</span>
      </div>
    </figure>
  </div>
</section>

<section class="numbers" aria-labelledby="numbers-h">
  <div class="wrap">
    <h2 id="numbers-h">{esc(tx(ui["numbers_title"], lang))}</h2>
    {render_numbers(lang)}
  </div>
</section>

<section class="section wrap" id="work" aria-labelledby="work-h">
  <h2 id="work-h">{esc(tx(ui["work_title"], lang))}</h2>
  {render_work(lang)}
</section>

<section class="section projects" id="projects" aria-labelledby="projects-h">
  <div class="wrap">
    <h2 id="projects-h">{esc(tx(ui["projects_title"], lang))}</h2>
    <p class="intro">{esc(tx(ui["projects_intro"], lang))}</p>
    {render_featured(lang, p)}
    <h3 class="sub">{esc(tx(ui["more_title"], lang))}</h3>
    {render_more(lang)}
  </div>
</section>

<section class="section wrap" id="how" aria-labelledby="how-h">
  <h2 id="how-h">{esc(tx(ui["how_title"], lang))}</h2>
  <div class="habits">{render_how(lang)}</div>
</section>

<section class="section wrap" id="background" aria-labelledby="bg-h">
  <h2 id="bg-h">{esc(tx(ui["background_title"], lang))}</h2>
  {render_background(lang)}
</section>

<section class="contact" id="contact" aria-labelledby="contact-h">
  <div class="wrap contact-inner">
    <div>
      <h2 id="contact-h">{esc(tx(ui["contact_title"], lang))}</h2>
      <p>{esc(tx(ui["contact_text"], lang))}</p>
    </div>
    <div class="contact-actions">
      <a class="contact-mail" href="mailto:{C.EMAIL}">{C.EMAIL}</a>
      <p class="contact-links">
        <a href="{C.LINKEDIN}" rel="noopener">{icon("linkedin")}LinkedIn</a>
        <a href="{C.GITHUB}" rel="noopener">{icon("github")}GitHub</a>
        <a href="{p}{C.CV_PDF[lang]}" download>{icon("download")}{esc(tx(ui["cv"], lang))}</a>
      </p>
    </div>
  </div>
</section>
</main>
</body>
</html>
"""


# ---------------------------------------------------------------- resume.json


def resume_json() -> dict:
    lang = "en"
    work = []
    for job in C.WORK:
        highlights = []
        for p in work_projects(job):
            head = tx(p["title"], lang)
            body = first_sentence(tx(p["summary"], lang)) if p.get("summary") else ""
            highlights.append(f"{head}. {body}".strip())
            highlights += [strip_tags(tx(b, lang)) for b in p["bullets"]]
        start = {"renault": "2026-01", "itacyl": "2025-04"}[job["id"]]
        end = {"renault": "", "itacyl": "2025-07"}[job["id"]]
        work.append({
            "name": job["org"], "position": tx(job["role"], lang), "location": tx(job["place"], lang),
            "startDate": start, "endDate": end, "summary": strip_tags(tx(job["intro"], lang)),
            "highlights": highlights,
        })
    projects = []
    for p in C.FEATURED:
        projects.append({
            "name": tx(p["title"], lang), "description": strip_tags(tx(p["summary"], lang)),
            "highlights": [strip_tags(tx(b, lang)) for b in p["bullets"]],
            "keywords": [tx(C.TECHNIQUES[t], lang) for t in p["tags"]],
            "startDate": p["atlas"]["start"], **({"url": urljoin(C.SITE_URL, p["links"][0][1])} if p["links"] else {}),
        })
    for p in C.MORE:
        projects.append({
            "name": tx(p["title"], lang), "description": strip_tags(tx(p["text"], lang)),
            "keywords": [tx(C.TECHNIQUES[t], lang) for t in p["tags"]],
            "startDate": p["atlas"]["start"], **({"url": main_link(p["link"])} if p["link"] else {}),
        })
    e = C.EDUCATION
    return {
        "$schema": "https://raw.githubusercontent.com/jsonresume/resume-schema/master/schema.json",
        "basics": {
            "name": "Alex Cugnod Segovia",
            "label": tx(C.UI["hero_role"], lang),
            "email": C.EMAIL,
            "url": C.SITE_URL,
            "summary": strip_tags(tx(C.UI["hero_lead"], lang)),
            "location": {"city": "Valladolid", "countryCode": "ES", "region": "Castilla y León"},
            "profiles": [
                {"network": "LinkedIn", "url": C.LINKEDIN},
                {"network": "GitHub", "username": "aleex-cs", "url": C.GITHUB},
            ],
        },
        "work": work,
        "education": [{
            "institution": tx(e["school"], lang), "area": "Statistics", "studyType": "Bachelor",
            "startDate": "2021-09", "endDate": "2025-07", "score": "Thesis 9.8/10", "url": C.TFG_URL,
        }],
        "certificates": [
            {"name": n, "issuer": tx(by, lang), **({"url": u} if u else {})} for n, by, u in C.TRAINING
        ],
        "skills": [{"name": tx(a, lang), "keywords": [k.strip() for k in b.split(",")]} for a, b in C.TOOLBOX],
        "languages": [{"language": tx(a, lang), "fluency": tx(b, lang)} for a, b, _ in C.LANGUAGES],
        "projects": projects,
        "meta": {"canonical": f"{C.SITE_URL}resume.json", "lastModified": NOW.isoformat()},
    }


def main() -> None:
    for lang in LANGS:
        out = ROOT / PATHS[lang] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
    (ROOT / "resume.json").write_text(json.dumps(resume_json(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote resume.json")


if __name__ == "__main__":
    main()
