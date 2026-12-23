"""G1, Chapter 12, fig:chapter-map. The path of the chapter: five stops. The first four change the shape of one
chromosome, by losing, doubling, turning or swapping a stretch; the last changes the count of whole sets. Not to
scale.
"""

from _g1_12 import CODE, bands, hbar, w  # noqa: F401
from bhb.figlib import figure

HW = 0.09


def seg_bar(c, x, y, letters, cut=None, colour="ink"):
    """A short chromosome centred at x with a lettered segment at each slot; cut hides one slot to leave a gap."""
    n = len(letters)
    step = 0.17
    x0 = x - (n - 1) * step / 2
    xs = [x0 + i * step for i in range(n)]
    hbar(c, xs[0] - 0.08, xs[-1] + 0.08, y, hw=HW, colour=colour, fill="white")
    for i, (xx, ch) in enumerate(zip(xs, letters)):
        if cut is not None and i == cut:
            continue
        c.segment((xx, y - HW + 0.01), (xx, y + HW - 0.01), color=colour, width=1.2)


def missing(c, x, y):
    hbar(c, x - 0.45, x - 0.08, y, hw=HW, colour="ink", fill="white")
    hbar(c, x + 0.12, x + 0.45, y, hw=HW, colour="ink", fill="white")
    bands(c, [x - 0.33, x - 0.19], y, hw=HW, colour="ink", width=1.2)
    bands(c, [x + 0.25, x + 0.39], y, hw=HW, colour="ink", width=1.2)
    c.text((x + 0.02, y - 0.26), "gap", pos="below", size="footnotesize", color="mutedtext")


def doubled(c, x, y):
    hbar(c, x - 0.45, x + 0.45, y, hw=HW, colour="ink", fill="white")
    bands(c, [x - 0.33, x - 0.19], y, hw=HW, colour="ink", width=1.2)
    bands(c, [x - 0.02, x + 0.13], y, hw=HW, colour="accent", width=1.9)
    bands(c, [x + 0.3, x + 0.42], y, hw=HW, colour="ink", width=1.2)


def turned(c, x, y):
    hbar(c, x - 0.45, x + 0.45, y, hw=HW, colour="ink", fill="white")
    bands(c, [x - 0.36, x - 0.24], y, hw=HW, colour="ink", width=1.2)
    bands(c, [x - 0.1, x + 0.05, x + 0.2], y, hw=HW, colour="accent", width=1.9)
    bands(c, [x + 0.34], y, hw=HW, colour="ink", width=1.2)
    c.arc((x + 0.05, y + 0.14), 0.18, 20, 160, color="muted", width=0.8, arrow="<-")


def swapped(c, x, y):
    hbar(c, x - 0.45, x + 0.05, y + 0.14, hw=HW, colour="ink", fill="white")
    bands(c, [x + 0.0], y + 0.14, hw=HW, colour="accent", width=1.9)
    hbar(c, x - 0.05, x + 0.45, y - 0.14, hw=HW, colour="muted", fill="white")
    bands(c, [x - 0.0], y - 0.14, hw=HW, colour="ink", width=1.6)


def whole_sets(c, x, y):
    for dy in (0.2, 0.0, -0.2):
        hbar(c, x - 0.42, x + 0.42, y + dy, hw=0.07, colour="ink", fill="white")
        bands(c, [x - 0.28, x - 0.09, x + 0.12, x + 0.3], y + dy, hw=0.07, colour="ink", width=1.0)


STOPS = [
    (1.0, missing, ["A piece", "goes missing"]),
    (3.0, doubled, ["A piece", "doubled"]),
    (5.0, turned, ["A piece", "turned around"]),
    (7.0, swapped, ["Pieces", "swapped"]),
    (9.0, whole_sets, ["Whole", "sets"]),
]


@figure("g1-12-chapter-map", size=(w(0.9), 2.6), aspect="auto",
        alt="A path with five stops, left to right, each with a small icon drawn as a chromosome bar with lettered"
            " segments. A piece goes missing: a bar with one segment cut out and a gap. A piece doubled: a bar with"
            " one segment drawn twice in a row. A piece turned around: a bar with three middle segments in reversed"
            " order. Pieces swapped: two different bars, each carrying a piece that came from the other. Whole sets:"
            " three identical bars stacked together, standing for three sets of chromosomes.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.95)
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
