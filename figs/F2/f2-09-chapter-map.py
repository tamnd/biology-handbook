"""F2, Chapter 9, fig:chapter-map. Six stops: the gas as a crowd, the gas laws, the air as a column, partial
pressure, gases that dissolve, and oxygen to the blood. The last stop sits a little above the line."""

import math

from _f2_09 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def crowd(c, x, y):
    c.rounded_rect(x - 0.22, y - 0.18, x + 0.22, y + 0.18, 0.04, color="ink", width=0.8)
    for dx, dy in ((-0.1, 0.06), (0.08, 0.1), (-0.04, -0.08), (0.12, -0.05), (-0.14, -0.02)):
        c.point((x + dx, y + dy), color="muted", r=1.3)


def laws(c, x, y):
    c.rounded_rect(x - 0.2, y - 0.16, x + 0.2, y + 0.16, 0.04, color="ink", width=0.8)
    c.text((x, y), "pVT", pos="center", size="footnotesize", color="accent")


def column(c, x, y):
    c.rounded_rect(x - 0.1, y - 0.2, x + 0.1, y + 0.2, 0.03, color="ink", width=0.8)
    for k, yy in enumerate((-0.14, -0.08, -0.02, 0.06, 0.14)):
        c.point((x, yy + y), color="muted", r=max(1.6 - 0.25 * k, 0.7))


def mixture(c, x, y):
    c.rounded_rect(x - 0.22, y - 0.18, x + 0.22, y + 0.18, 0.04, color="ink", width=0.8)
    for dx, dy, dark in ((-0.1, 0.06, True), (0.08, 0.1, False), (-0.04, -0.08, True),
                         (0.12, -0.05, True), (-0.14, -0.04, True)):
        c.point((x + dx, y + dy), color="ink" if dark else "accent", r=1.5)


def bubbles(c, x, y):
    c.region([(x - 0.2, y - 0.18), (x + 0.2, y - 0.18), (x + 0.2, y), (x - 0.2, y)], color="water", k=0.4)
    for dx, yy in ((-0.08, 0.02), (0.04, 0.1), (0.12, 0.16)):
        c.circle((x + dx, y + yy), 0.04, color="water", width=0.7)


def scurve(c, x, y):
    pts = [(x - 0.2 + 0.4 * t / 10, y - 0.16 + 0.32 / (1 + math.exp(-(t - 5) * 1.1))) for t in range(11)]
    c.spline(pts, color="accent", width=1.1)


STOPS = [
    (1.0, crowd, ["Air is", "a crowd"], False),
    (3.1, laws, ["The gas", "laws"], False),
    (5.2, column, ["The air as", "a column"], False),
    (7.3, mixture, ["Partial", "pressure"], False),
    (9.4, bubbles, ["Gases that", "dissolve"], False),
    (11.5, scurve, ["Oxygen to", "the blood"], True),
]


@figure("f2-09-chapter-map", size=(w(0.9), 2.3), aspect="auto",
        alt="A path with six stops, left to right, each with a small icon. Air is a crowd, dots in a box. The gas"
            " laws, a box marked p V T. The air as a column, a tall box of thinning dots. Partial pressure, a box of"
            " two kinds of dot. Gases that dissolve, bubbles rising from a liquid. Oxygen to the blood, an S-shaped"
            " curve. The last stop sits a little above the line.")
def chapter_map(c):
    c.path([(0.4, 0), (11.9, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title, raised in STOPS:
        yline = 0.0
        c.point((x, yline), color="accent" if raised else "ink", r=2.2)
        icon(c, x, 0.95 + (0.0 if not raised else 0.0))
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
    c.text((11.5, 1.6), "the answer", pos="above", size="footnotesize", color="accent")
