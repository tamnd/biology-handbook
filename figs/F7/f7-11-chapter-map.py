"""F7, Chapter 11, fig:f7-11-chapter-map. The seven stops of the chapter."""

from _f7_11 import CODE, PALE, card, current, head, inch, letter, lines, pore, say, spot, tint  # noqa: F401
from bhb.figlib import figure

W, H = 1.52, 1.0


def ladder(c, x, y):
    for lane, rows in enumerate(((0.2, -0.12), (0.06,), (-0.04, 0.13), (-0.2,))):
        for dy in rows:
            c.rounded_rect(x - 0.36 + 0.24 * lane - 0.08, y + dy - 0.018, x - 0.36 + 0.24 * lane + 0.08, y + dy + 0.018, 0.01, fill="ink", color=None)


def peaks(c, x, y):
    import numpy as np
    for k, a in enumerate("series3 series1 series4 series2".split()):
        t = np.linspace(-0.13, 0.13, 25)
        c.spline(np.stack([x - 0.33 + 0.22 * k + t, y - 0.18 + 0.36 * np.exp(-(t / 0.055) ** 2)], axis=1), color=a, width=1.4)


def clusters(c, x, y):
    for dx, dy, a in ((-0.36, 0.08, "A"), (-0.1, -0.1, "T"), (0.12, 0.12, "G"), (0.38, -0.05, "C")):
        spot(c, x + dx, y + dy, 0.105, a)


def hole(c, x, y):
    pore(c, x - 0.25, y - 0.02, 0.62)
    c.polyline([(x - 0.25, y + 0.26), (x - 0.25, y - 0.24)], color="series1", width=1.6)
    pts, u = [], x + 0.12
    for v in (0.1, -0.14, 0.02, 0.16, -0.05):
        pts += [(u, y + v), (u + 0.1, y + v)]
        u += 0.1
    c.polyline(pts, color="ink", width=1.1)


def faults(c, x, y):
    for row, words in ((0.12, "ACATTTTG"), (-0.12, "ACGTTT-G")):
        for i, a in enumerate(words):
            hot = (i, row) in ((2, -0.12), (6, -0.12))
            c.text((x - 0.42 + 0.12 * i, y + row), r"\texttt{" + a + "}", color="series2" if hot else "ink")


def stack(c, x, y):
    for k in range(6):
        off = (0.1, -0.12, 0.04, -0.05, 0.14, -0.1)[k]
        c.segment((x - 0.34 + off, y + 0.2 - 0.08 * k), (x + 0.34 + off, y + 0.2 - 0.08 * k), color="muted", width=1.6)
    c.rounded_rect(x - 0.05, y - 0.26, x + 0.05, y + 0.26, 0.02, fill=None, color="series2", width=1.3)


def scales(c, x, y):
    for k, w in enumerate((0.16, 0.42, 0.95)):
        c.rounded_rect(x - w / 2, y + 0.16 - 0.17 * k, x + w / 2, y + 0.24 - 0.17 * k, 0.03, fill="series1", color=None)


STOPS = [("1", "chains that stop", ladder), ("2", "four colours", peaks), ("3", "a million spots", clusters),
         ("4", "one long thread", hole), ("5", "kinds of error", faults), ("6", "thirty reads", stack), ("7", "across scales", scales)]


@figure(
    "f7-11-chapter-map",
    size=(5.29, 3.5),
    alt=(
        "Seven numbered boxes joined by arrows, each with a small picture: 1 chains that stop, 2 four colours, 3 a million "
        "spots, 4 one long thread, 5 kinds of error, 6 thirty reads, 7 across scales."
    ))
def chapter_map(c):
    inch(c)
    spots = [(0, 0), (1.85, 0), (3.7, 0), (3.7, -1.25), (1.85, -1.25), (0, -1.25), (0, -2.5)]
    for k, ((x, y), (n, words, icon)) in enumerate(zip(spots, STOPS)):
        wide = W if k < 6 else W
        card(c, x - wide / 2, y - H / 2, x + wide / 2, y + H / 2)
        c.text((x - W / 2 + 0.11, y + H / 2 - 0.13), r"\textbf{" + n + "}")
        icon(c, x + 0.05, y + 0.1)
        say(c, x, y - H / 2 + 0.13, words)
        if k < 6:
            u, v = spots[k + 1]
            dx, dy = (u > x) - (u < x), (v > y) - (v < y)
            c.arrow((x + dx * (W / 2 + 0.03), y + dy * (H / 2 + 0.03)), (u - dx * (W / 2 + 0.03), v - dy * (H / 2 + 0.03)), color="muted", width=1.4)
    lines(c, (0.95, -2.5), "What is measured?|What is assumed?|How does it fail?", pos="right", align="left", gap=0, color="mutedtext")
