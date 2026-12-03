#!/usr/bin/env python3
"""Renders the profile graphics as SVG and PNG, light and dark.

They are drawn in GitHub's own palette and a neutral system face so that they
read as part of the page rather than as inserted advertising. Nothing is
decorative: the funnel is the method the whole page argues for, the career
strip is the dates from the CV, the gate is the output of
`python3 examples/run_example.py` in grounded-ai-evals, and the error map is
`findings/results/error_prices.csv` in ames-house-prices.

Two rules keep them readable on a phone, where GitHub scales any image down to
roughly 370 CSS pixels:

* the canvas is 880 wide, so the scale factor is about 0.42;
* nothing is smaller than 20px, which lands at 8px — and the lines that carry
  the argument are 26px or more, which lands at 11px.

That budget is the whole design constraint. A figure that needs more rows than
fit under it is a figure that belongs in the text instead.

Needs `rsvg-convert`. Any neutral grotesque will do for the text; Helvetica
Neue is close to the face GitHub actually renders with.

    python3 tools/build_assets.py      # writes into assets/
"""
from __future__ import annotations

import pathlib
import subprocess

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
UI = "Helvetica Neue"
W = 880                      # see the note above before widening this

# GitHub Primer, light and dark.
THEMES = {
    "light": dict(canvas="#ffffff", subtle="#f6f8fa", border="#d1d9e0",
                  fg="#1f2328", muted="#59636e", faint="#818b98",
                  accent="#0969da", accentsoft="#ddf4ff", ok="#1a7f37",
                  warn="#9a6700", warnbg="#fff8c5"),
    "dark": dict(canvas="#0d1117", subtle="#151b23", border="#3d444d",
                 fg="#e6edf3", muted="#9198a1", faint="#6e7681",
                 accent="#4493f8", accentsoft="#121d2f", ok="#3fb950",
                 warn="#d29922", warnbg="#282215"),
}


def t(x, y, s, size=26, weight=400, fill="fg", anchor="start", th=None,
      family=UI, ls=None):
    col = th[fill] if (th and fill in th) else fill
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    l = f' letter-spacing="{ls}"' if ls else ""
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{col}"{a}{l}>{s}</text>')


def svg(w, h, body, th):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img">\n'
            f'<rect width="{w}" height="{h}" fill="{th["canvas"]}"/>\n{body}\n</svg>\n')


# ------------------------------------------------------------ the method ----
def method(th):
    """The loop the rest of the page is evidence for: open it, close it, run it.

    A funnel rather than a flow chart, because the claim is about narrowing:
    every row below is a decision the row above it made possible."""
    MID, TOP, BOT = 370, 680, 440      # funnel centre and its two widths
    ROW, GAP, Y0 = 66, 12, 212

    rows = [
        ("The problem, on the user's side", False),
        ("Every option that could work", False),
        ("One design that fits the budget", True),
        ("Built: spec, tests, one gate", True),
        ("Running, and operated", True),
    ]
    H = Y0 + len(rows) * (ROW + GAP) + 58
    # open · close · deliver, as brackets down the right-hand side
    groups = [("open", 0, 1), ("close", 2, 2), ("deliver", 3, 4)]

    p = [t(28, 62, "Leonardo Bornhäußer", 44, 600, "fg", th=th),
         t(28, 104, "From design into the technical solution", 27, 400,
           "muted", th=th),
         f'<line x1="28" y1="140" x2="{W-28}" y2="140" '
         f'stroke="{th["border"]}" stroke-width="1"/>',
         t(28, 180, "The same loop in every project:", 24, 400, "faint", th=th)]

    def row_y(i):
        return Y0 + i * (ROW + GAP)

    for i, (label, closed) in enumerate(rows):
        w = TOP + (BOT - TOP) * i / (len(rows) - 1)
        x = MID - w / 2
        y = row_y(i)
        # Grey all the way down; the only thing that darkens is the frame, so
        # the funnel reads as narrowing rather than as five coloured states.
        p.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{ROW}" '
                 f'rx="10" fill="{th["subtle"]}" '
                 f'stroke="{th["muted"] if closed else th["border"]}" '
                 f'stroke-width="{1.5 if closed else 1}"/>')
        p.append(t(MID, y + 43, label, 26, 500, "fg", anchor="middle", th=th))

    bx = MID + TOP / 2 + 14
    for name, a, b in groups:
        y1, y2 = row_y(a), row_y(b) + ROW
        p.append(f'<path d="M{bx} {y1} h10 v{y2-y1} h-10" fill="none" '
                 f'stroke="{th["border"]}" stroke-width="1"/>')
        p.append(t(bx + 20, (y1 + y2) / 2 + 8, name, 23, 500, "muted", th=th))

    p.append(t(28, H - 20, "Design opens the space. Architecture closes it.",
               23, 400, "faint", th=th))
    return svg(W, H, "\n".join(p), th)


# ----------------------------------------------------------------- career ----
def career(th):
    """Dates from the CV at adminleo.github.io/cv."""
    X0, X1, Y0, Y1 = 28, W - 28, 2019.0, 2027.0

    def x(year):
        return X0 + (year - Y0) / (Y1 - Y0) * (X1 - X0)

    rows = [
        (2019.5, 2021.75, "Transformation and technology consultant"),
        (2021.25, 2022.83, "Proxy product owner · Sparkassen-Finanzgruppe"),
        (2022.83, 2025.25, "Co-founder, head of operations · Camsol"),
        (2024.25, 2026.9, "Managing director and CTO · Creativate"),
    ]

    p = [t(28, 46, "The roles overlap", 30, 600, "fg", th=th),
         t(28, 80, "because the next one started before the last one ended",
           23, 400, "muted", th=th)]

    y = 124
    for j, (a, b, role) in enumerate(rows):
        current = j == len(rows) - 1
        p.append(t(28, y, role, 24, 600 if current else 500, "fg", th=th))
        p.append(f'<rect x="{x(a):.0f}" y="{y+12}" width="{x(b)-x(a):.0f}" '
                 f'height="16" rx="8" '
                 f'fill="{th["muted"] if current else th["border"]}"/>')
        y += 56

    H = y + 86
    p.append(f'<line x1="{X0}" y1="{y-6}" x2="{X1}" y2="{y-6}" '
             f'stroke="{th["border"]}" stroke-width="1"/>')
    for year in (2020, 2022, 2024, 2026):
        p.append(t(x(year), y + 24, str(year), 21, 400, "faint",
                   anchor="middle", th=th))
    p.append(t(28, H - 18, "Leading software projects since 2014.", 21, 400,
               "faint", th=th))
    return svg(W, H, "\n".join(p), th)


# ----------------------------------------------- grounded-ai-evals release ----
def gate(th):
    """Layers and figures from examples/run_example.py in grounded-ai-evals."""
    MID, TOP, BOT = 440, 800, 560
    ROW, GAP, Y0 = 62, 12, 128
    GATE = ROW + 56

    layers = [("1", "Is what we stored true and sourced?"),
              ("2", "Is the schema consistent?"),
              ("3", "Does every claim trace to a source?"),
              ("4", "Better than a plain model and RAG?")]

    p = [t(28, 50, "Four layers, in order", 30, 600, "fg", th=th),
         t(28, 84, "each one is only meaningful once the one above it holds",
           23, 400, "muted", th=th)]

    for i, (n, q) in enumerate(layers):
        w = TOP + (BOT - TOP) * i / (len(layers) - 1)
        x = MID - w / 2
        y = Y0 + i * (ROW + GAP)
        p.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{ROW}" '
                 f'rx="10" fill="{th["subtle"]}" stroke="{th["border"]}" '
                 f'stroke-width="1"/>')
        p.append(t(x + 24, y + 40, n, 24, 600, "faint", th=th))
        p.append(t(x + 58, y + 40, q, 25, 500, "fg", th=th))

    y = Y0 + len(layers) * (ROW + GAP) + 34
    H = y + GATE + 56
    p.append(f'<rect x="{MID-BOT/2:.0f}" y="{y}" width="{BOT}" height="{GATE}" '
             f'rx="10" fill="{th["warnbg"]}" stroke="{th["warn"]}" stroke-width="1"/>')
    p.append(t(MID, y + 40, "Release gate: BLOCKED", 27, 600, "warn",
               anchor="middle", th=th))
    p.append(t(MID, y + 76, "provenance coverage 0.80, needs 0.95", 23, 400,
               "fg", anchor="middle", th=th))
    p.append(t(MID, y + 104, "two more checks named, both baselines passed", 23,
               400, "muted", anchor="middle", th=th))

    p.append(t(28, H - 18, "No weighted mean: an average would have waved this "
                           "through.", 21, 400, "faint", th=th))
    return svg(W, H, "\n".join(p), th)


# ------------------------------------------------------------ Ames errors ----
def ames(th):
    """Figures from ames-house-prices/findings/results/error_prices.csv."""
    H = 330
    LO, HI, X0, X1 = 150_000, 340_000, 70, W - 40
    CUT, BAND, AX = 250_580, 17_420, 214

    def x(v):
        return X0 + (v - LO) / (HI - LO) * (X1 - X0)

    p = [t(28, 46, "Every mistake sits on the line", 30, 600, "fg", th=th),
         t(28, 80, "1,460 houses, called expensive above $250,580", 23, 400,
           "muted", th=th)]

    p.append(f'<rect x="{x(CUT-BAND):.0f}" y="{AX-52}" '
             f'width="{x(CUT+BAND)-x(CUT-BAND):.0f}" height="104" '
             f'fill="{th["warnbg"]}"/>')
    p.append(f'<line x1="{X0}" y1="{AX}" x2="{X1}" y2="{AX}" '
             f'stroke="{th["border"]}" stroke-width="1"/>')
    p.append(f'<line x1="{x(CUT):.0f}" y1="{AX-74}" x2="{x(CUT):.0f}" '
             f'y2="{AX+62}" stroke="{th["warn"]}" stroke-width="2" '
             f'stroke-dasharray="6 5"/>')
    p.append(t(x(CUT), AX - 86, "$250,580", 23, 600, "warn", anchor="middle", th=th))

    for v, r, label, col, anchor in (
            (190_000, 30, "called cheap", "faint", "middle"),
            (310_000, 22, "called expensive", "muted", "middle"),
            (238_500, 11, "16 false alarms", "warn", "end"),
            (268_000, 15, "58 missed", "warn", "start")):
        op = "0.45" if col in ("faint", "muted") else "0.9"
        p.append(f'<circle cx="{x(v):.0f}" cy="{AX}" r="{r}" fill="{th[col]}" '
                 f'fill-opacity="{op}"/>')
        lx = x(v) + (0 if anchor == "middle" else (-20 if anchor == "end" else 20))
        ly = AX + r + 38 if anchor == "middle" else AX - 40
        p.append(t(lx, ly, label, 23, 500,
                   "fg" if col != "warn" else "warn", anchor=anchor, th=th))

    p.append(t(28, H - 22, "So predict the price and apply the rule afterwards: "
                           "F1 0.843 against 0.813, p = 0.0098.", 21, 400,
               "faint", th=th))
    return svg(W, H, "\n".join(p), th)


def main():
    OUT.mkdir(exist_ok=True)
    for name, fn in (("method", method), ("career", career),
                     ("eval-gate", gate), ("ames-errors", ames)):
        for theme, th in THEMES.items():
            s = OUT / f"{name}-{theme}.svg"
            s.write_text(fn(th), encoding="utf-8")
            subprocess.run(["rsvg-convert", "-z", "2", str(s), "-o",
                            str(OUT / f"{name}-{theme}.png")], check=True)
            print("  ", f"{name}-{theme}")


if __name__ == "__main__":
    main()
