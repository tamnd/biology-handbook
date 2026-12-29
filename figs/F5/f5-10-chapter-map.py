"""F5, Chapter 10, fig:f5-10-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small
drawing."""

import numpy as np

from _f5_10 import CODE, ILL, OVER, SUS, beds, figurine, final, lines, school, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.38
TOP = 3            # the layer of the lines, above the white disc of a stop


def small(c, x, y, colour, a=0.075):
    c.rounded_rect(x - a, y - a, x + a, y + a, 0.03, color=colour, width=0.9, fill=tint(colour, 0.75))


def boxes(c, x, y):
    for a, colour in ((-0.24, SUS), (0, ILL), (0.24, OVER)):
        small(c, x + a, y, colour)
    for a in (-0.12, 0.12):
        c.arrow((x + a - 0.045, y), (x + a + 0.045, y), width=0.9)


def axes(c, x, y):
    c.path([(x - 0.24, y + 0.2), (x - 0.24, y - 0.18), (x + 0.26, y - 0.18)], color="ink", width=0.8)


def threshold(c, x, y):
    axes(c, x, y)
    c.segment((x - 0.24, y - 0.16), (x + 0.22, y + 0.18), color=ILL, width=1.4)
    c.segment((x - 0.24, y + 0.01), (x + 0.24, y + 0.01), color=OVER, width=1.4)


def wave(c, x, y, mark=False):
    axes(c, x, y)
    rows = school(990, 45)[::50]
    c.path([(x - 0.23 + 0.47 * t / 45, y - 0.17 + 0.3 * i / 158) for t, _, i, _ in rows], color=ILL, width=1.5)
    if mark:
        c.segment((x - 0.23 + 0.47 * 17.5 / 45, y - 0.18), (x - 0.23 + 0.47 * 17.5 / 45, y + 0.13), color="ink", width=0.8, dash="dashed")


def peak(c, x, y):
    wave(c, x, y, mark=True)


def left_over(c, x, y):
    for k in range(5):
        c.shapes(figurine(x - 0.27 + 0.135 * k, y - 0.13, 0.26), layer=TOP, color=SUS if k == 4 else None, width=0.7, fill="white" if k == 4 else ILL)


def in_bed(c, x, y):
    axes(c, x, y)
    for k, n in enumerate(beds()):
        c.circle((x - 0.21 + 0.034 * k, y - 0.15 + 0.31 * n / 298), 0.017, color=None, fill=ILL, n=10)


def ampoule(c, x, y):
    """A shield with a person behind it."""
    t = np.linspace(0, 1, 9)
    side = [(0.2 * (1 - s ** 2.2), 0.14 - 0.36 * s) for s in t]
    outline = [(-a, b) for a, b in side[::-1]] + [(-0.1, 0.17), (0, 0.22), (0.1, 0.17)] + side
    c.polygon([(x + a, y + b) for a, b in outline], fill=tint(OVER, 0.75), color=OVER, width=1.0)
    c.shapes(figurine(x, y - 0.13, 0.28), layer=TOP, color=SUS, width=0.6, fill="white")


def missing(c, x, y):
    small(c, x - 0.16, y - 0.05, SUS)
    small(c, x + 0.16, y - 0.05, OVER)
    c.arrow((x - 0.075, y - 0.05), (x + 0.075, y - 0.05), width=0.9)
    c.spline([(x + 0.16, y + 0.04), (x + 0.08, y + 0.17), (x - 0.08, y + 0.17), (x - 0.16, y + 0.04)], color="ink", width=0.8, dash="dashed", arrow="->")
    c.text((x, y - 0.23), "\\textbf{?}")


STOPS = [
    (0.7, 2.6, boxes, ["Three", "boxes"]),
    (1.98, 2.6, threshold, ["The", "threshold"]),
    (3.26, 2.6, peak, ["The", "peak"]),
    (4.5, 2.6, left_over, ["The final", "size"]),
    (0.95, 0.9, in_bed, ["A school", "in 1978"]),
    (2.62, 0.9, ampoule, ["Vaccination"]),
    (4.3, 0.9, missing, ["What is", "left out"]),
]


@figure("f5-10-chapter-map", size=(W, H), aspect="equal",
        alt="Seven stops on a path in two rows. Upper row: three boxes, the threshold, the peak, the final size. Lower"
            " row: a school in 1978, vaccination, what is left out.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.6, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.15
    c.path([(0.15, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.2, low)], color="muted", width=1.1, arrow="->")
    c.text((2.65, 3.3), "\\strut the model", color="mutedtext")
    c.text((2.65, 1.5), "\\strut the model meets the world", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
