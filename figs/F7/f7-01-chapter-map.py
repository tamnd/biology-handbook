"""F7, Chapter 1, fig:f7-01-chapter-map. The six sections in three rows."""

from _f7_01 import CODE, CUT, KNOWN, SLOPE, bar, card, flask, inch, lines, say, yeast  # noqa: F401
from bhb.figlib import figure, tint

W, H = 1.36, 0.98


def dots(c, x, y):
    c.segment((x - 0.38, y - 0.24), (x + 0.38, y - 0.24), width=0.9)
    c.segment((x - 0.38, y - 0.24), (x - 0.38, y + 0.3), width=0.9)
    for dx, h, s in ((-0.16, 1.0, 0.2), (0.2, 3.0, 0.36)):
        bar(c, x + dx, y - 0.24 + 0.14 * (h - s), y - 0.24 + 0.14 * (h + s), "accent", 0.035)
        c.point((x + dx, y - 0.24 + 0.14 * h), color="accent", r=2.4)


def cell(c, x, y):
    yeast(c, x + 0.06, y - 0.03, 0.22, width=0.8)
    c.arrow((x - 0.46, y + 0.25), (x - 0.24, y + 0.09), color="accent", width=1.1)


def less(c, x, y):
    for k in range(4):
        h = 0.52 * 0.8 ** k
        c.polygon([(x - 0.4 + 0.21 * k, y - 0.24), (x - 0.25 + 0.21 * k, y - 0.24), (x - 0.25 + 0.21 * k, y - 0.24 + h), (x - 0.4 + 0.21 * k, y - 0.24 + h)],
                  fill=tint("accent", 0.55), color="accent", width=0.8)


def one(c, x, y):
    for k in (-1, 0, 1):
        flask(c, x + 0.36 * k, y - 0.23, 0.4, width=0.8)
        c.point((x + 0.36 * k, y + 0.27), color="accent", r=1.9)


def aims(c, x, y):
    spots = (((-0.14, 0.1), (0.13, -0.02), (-0.04, -0.15), (0.09, 0.14)), ((0.08, 0.1), (0.12, 0.13), (0.13, 0.07), (0.075, 0.145)))
    for dx, shots in zip((-0.29, 0.29), spots, strict=True):
        for r in (0.24, 0.15, 0.06):
            c.circle((x + dx, y), r, color="muted", width=0.8)
        for u, v in shots:
            c.point((x + dx + u, y + v), color="accent", r=1.6)


def line(c, x, y):
    c.segment((x - 0.4, y - 0.25), (x + 0.4, y - 0.25), width=0.9)
    c.segment((x - 0.4, y - 0.25), (x - 0.4, y + 0.29), width=0.9)

    def at(a, b):
        return x - 0.4 + 0.76 * a / 90, y - 0.25 + 0.52 * b / 450

    c.segment(at(0, CUT), at(90, CUT + 90 * SLOPE), color="accent", width=1.1)
    for a, b in KNOWN:
        c.point(at(a, b), r=1.8)


ROWS = [
    ("Walk|back", [("1", "two dots", dots), ("2", "back to the cell", cell)]),
    ("Doubt", [("3", "what is lost", less), ("4", "what is one", one), ("5", "noise and lean", aims)]),
    ("Tie|down", [("6", "known samples", line)]),
]


@figure(
    "f7-01-chapter-map",
    size=(5.29, 3.5),
    alt=(
        "A map with six numbered boxes in three rows. Walk back: 1 two dots, 2 back to the cell. Doubt: 3 what is lost, "
        "with columns that get shorter, 4 what is one, with three flasks, and 5 noise and lean, with two targets. Tie "
        "down: 6 known samples, with five points on a line. Arrows lead from row to row."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.2
        lines(c, (-0.02, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.52 + i * 1.44
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.09)
            c.text((x, y - H / 2 + 0.12), r"\strut " + words)
    for x, y in ((1.52, 0), (2.96, 0), (1.52, -1.2)):
        c.arrow((x, y - H / 2 - 0.03), (x, y - 1.2 + H / 2 + 0.03), color="muted", width=1.2)
