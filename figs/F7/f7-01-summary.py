"""F7, Chapter 1, fig:f7-01-summary. The four moves of the chapter."""

from _f7_01 import CODE, CUT, KNOWN, SLOPE, bar, card, flask, head, inch, yeast  # noqa: F401
from bhb.figlib import figure, tint

W, H = 1.29, 1.95


def back(c, x):
    bar(c, x, 0.44, 0.7, "accent", 0.05)
    c.point((x, 0.57), color="accent", r=2.8)
    c.arrow((x, 0.36), (x, 0.02), width=1.1)
    yeast(c, x - 0.06, -0.38, 0.29)


def less(c, x):
    for k in range(4):
        h, u = 1.05 * 0.8 ** k, x - 0.48 + 0.25 * k
        c.polygon([(u, -0.6), (u + 0.19, -0.6), (u + 0.19, -0.6 + h), (u, -0.6 + h)], fill=tint("accent", 0.55), color="accent", width=0.8)
    c.segment((x - 0.55, -0.6), (x + 0.52, -0.6), width=0.9)


def one(c, x):
    for k in (-1, 0, 1):
        flask(c, x + 0.38 * k, 0.1, 0.4, width=0.8)
        c.point((x + 0.38 * k, 0.62), color="accent", r=2.2)
    flask(c, x, -0.64, 0.44, width=0.8)
    for k in (-1, 0, 1):
        c.point((x + 0.12 * k, -0.08), color="accent", r=2.2)
    c.segment((x - 0.3, -0.68), (x + 0.3, -0.02), width=1.6)
    c.segment((x - 0.3, -0.02), (x + 0.3, -0.68), width=1.6)


def tie(c, x):
    def at(a, b):
        return x - 0.5 + 1.0 * a / 90, -0.6 + 1.2 * b / 450

    c.segment(at(0, 0), at(92, 0), width=0.9)
    c.segment(at(0, 0), at(0, 460), width=0.9)
    c.segment(at(0, CUT), at(88, CUT + 88 * SLOPE), width=1.1)
    for a, b in KNOWN:
        c.point(at(a, b), r=2.1)
    u = (250 - CUT) / SLOPE
    c.polyline([at(0, 250), at(u, 250)], color="accent", width=1.1)
    c.arrow(at(u, 250), at(u, 8), color="accent", width=1.1)


@figure(
    "f7-01-summary",
    size=(5.29, 2.2),
    alt=(
        "Four panels. Walk back: a dot with a bar, and arrows down to a yeast cell. Count the losses: four columns, each "
        "shorter than the one before. Ask what is one: three flasks with a point each, and one flask with three points, "
        "crossed out. Tie it down: a line of known samples, and a path from a band to an amount."
    ))
def summary(c):
    inch(c)
    for k, (title, draw) in enumerate((("Walk back", back), ("Count the losses", less), ("Ask what is one", one), ("Tie it down", tie))):
        x = k * (W + 0.03)
        card(c, x - W / 2, -0.85, x + W / 2, -0.85 + H)
        head(c, x, -0.85 + H - 0.16, title)
        draw(c, x)
