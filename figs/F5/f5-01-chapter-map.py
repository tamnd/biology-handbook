"""F5, Chapter 1, fig:f5-01-chapter-map (index.md). The eight stops of the chapter in two rows, each with a small
drawing."""

import numpy as np

from _f5_01 import CODE, ILL, NOT_YET, OVER, cricket, dot, flow, lines, push, ring, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def small(c, x, y, colour, a=0.09):
    c.rounded_rect(x - a, y - a * 0.8, x + a, y + a * 0.8, 0.03, color=colour, width=0.9, fill=tint(colour, 0.8))


def city(c, x, y):
    c.path([(x - 0.27, y - 0.04), (x + 0.27, y - 0.04)], color="rna", width=1.8)
    c.path([(x - 0.17, y + 0.2), (x + 0.07, y - 0.04), (x + 0.07, y - 0.24)], color="plastid", width=1.8)
    for a, b in ((-0.2, -0.04), (-0.065, -0.04), (0.07, -0.04), (0.205, -0.04), (-0.045, 0.075), (0.07, -0.17)):
        c.circle((x + a, y + b), 0.034, color="ink", width=0.7, fill="white", n=14)


def boxes(c, x, y):
    small(c, x - 0.18, y - 0.04, NOT_YET)
    small(c, x + 0.18, y - 0.04, ILL)
    c.arrow((x - 0.08, y - 0.04), (x + 0.08, y - 0.04), width=0.9)
    c.spline([(x + 0.18, y + 0.05), (x + 0.1, y + 0.17), (x + 0.01, y + 0.02)], color="ink", width=0.7, dash="dashed", arrow="->")


def table(c, x, y):
    for k in range(4):
        for j in range(3):
            c.rounded_rect(x - 0.21 + 0.15 * j, y + 0.12 - 0.11 * k, x - 0.09 + 0.15 * j, y + 0.18 - 0.11 * k, 0.01, color=None,
                           fill=tint((NOT_YET, ILL, OVER)[j], 0.25 if k == 0 else 0.6))


def missing(c, x, y):
    small(c, x - 0.18, y + 0.04, ILL)
    small(c, x + 0.18, y + 0.04, OVER)
    c.arrow((x - 0.08, y + 0.04), (x + 0.08, y + 0.04), width=0.9)
    c.text((x, y - 0.18), "\\textbf{?}")


def singer(c, x, y):
    cricket(c, x + 0.08, y - 0.03, 0.36)


def curve(c, x, y):
    c.path([(x - 0.23, y + 0.2), (x - 0.23, y - 0.18), (x + 0.25, y - 0.18)], color="ink", width=0.8)
    c.spline([(x - 0.22, y - 0.13), (x - 0.12, y - 0.02), (x - 0.03, y + 0.13), (x + 0.07, y + 0.02), (x + 0.15, y - 0.12), (x + 0.24, y - 0.16)],
             color=ILL, width=1.4)


def sheet(c, x, y):
    c.polygon([(x - 0.17, y - 0.21), (x + 0.12, y - 0.21), (x + 0.12, y + 0.21), (x - 0.17, y + 0.21)], fill="white", color="ink", width=0.8)
    c.rounded_rect(x - 0.12, y + 0.06, x - 0.01, y + 0.15, 0.02, color="ink", width=0.7)
    c.arrow((x + 0.0, y + 0.105), (x + 0.1, y + 0.105), width=0.7)
    for k in range(3):
        c.segment((x - 0.11, y - 0.02 - 0.06 * k), (x + 0.06, y - 0.02 - 0.06 * k), color="muted", width=0.8)
    c.polygon([(x + 0.02, y - 0.16), (x + 0.05, y - 0.08), (x + 0.23, y + 0.12), (x + 0.28, y + 0.07), (x + 0.1, y - 0.13)], fill=tint("signal", 0.4),
              color="ink", width=0.7)


def scales(c, x, y):
    for a, s in ((-0.17, 0.5), (0.12, 1.0)):
        for m in (-1, 1):
            c.rounded_rect(x + a - 0.075 * s, y + m * 0.11 * s - 0.05 * s - 0.0, x + a + 0.075 * s, y + m * 0.11 * s + 0.05 * s, 0.02 * s, color="ink",
                           width=0.8, fill="white")
        c.segment((x + a, y - 0.055 * s), (x + a, y + 0.055 * s), color="ink", width=0.8, arrow="->")


STOPS = [
    (0.65, 2.55, city, ["A wrong", "map"]),
    (1.95, 2.55, boxes, ["Boxes", "and arrows"]),
    (3.25, 2.55, table, ["Four days", "by hand"]),
    (4.5, 2.55, missing, ["Assump-", "tions"]),
    (0.75, 0.85, singer, ["Crickets", "that predict"]),
    (2.0, 0.85, curve, ["Why it", "stops"]),
    (3.25, 0.85, sheet, ["Your own", "model"]),
    (4.5, 0.85, scales, ["Across", "scales"]),
]


@figure("f5-01-chapter-map", size=(W, H), aspect="equal",
        alt="A path with eight stops in two rows, each with a small drawing. Under the heading from a story to a rule:"
            " 1, a wrong map; 2, boxes and arrows; 3, four days by hand; 4, assumptions. Under the heading what a model"
            " can do: 5, crickets that predict; 6, why it stops; 7, your own model; 8, across scales.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.55, 0.85, 1.7
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.15
    c.path([(0.15, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.2, low)], color="muted", width=1.1, arrow="->")
    c.text((2.65, 3.25), "from a story to a rule", color="mutedtext")
    c.text((2.65, 1.42), "what a model can do", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
