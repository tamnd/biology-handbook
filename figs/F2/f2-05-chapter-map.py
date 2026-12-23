"""F2, Chapter 5, fig:chapter-map. Six stops along the chapter: the scale of weakness, then the four forces, with
the hydrogen bond and DNA given the most room."""

from _f2_05 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def stack(c, x, y):
    for k in range(3):
        c.segment((x - 0.18, y - 0.12 + k * 0.12), (x + 0.18, y - 0.12 + k * 0.12), color="ink", width=0.9)


def two_waters(c, x, y):
    c.circle((x - 0.16, y), 0.08, color="ink", width=0.8)
    c.circle((x + 0.16, y), 0.08, color="ink", width=0.8)
    c.segment((x - 0.08, y), (x + 0.08, y), color="ink", width=0.7, dash="dotted")


def ladder_open(c, x, y):
    c.segment((x - 0.18, y - 0.16), (x - 0.18, y + 0.16), color="ink", width=1.0)
    c.segment((x + 0.18, y - 0.16), (x + 0.18, y + 0.16), color="ink", width=1.0)
    for k in (-0.1, 0.06):
        c.segment((x - 0.18, y + k), (x + 0.18, y + k), color="ink", width=0.7)
    c.segment((x - 0.1, y + 0.16), (x + 0.1, y + 0.16), color="muted", width=0.7, dash="dotted")


def plus_minus(c, x, y):
    c.text((x - 0.15, y), "+", pos="center", size="footnotesize")
    c.text((x + 0.15, y), "\u2212", pos="center", size="footnotesize")


def fit(c, x, y):
    c.spline([(x - 0.2, y - 0.14), (x - 0.02, y - 0.02), (x - 0.2, y + 0.14)], color="ink", width=0.9)
    c.spline([(x + 0.02, y - 0.14), (x + 0.2, y - 0.02), (x + 0.02, y + 0.14)], color="ink", width=0.9)


def bead(c, x, y):
    c.circle((x, y), 0.13, fill=tint("accent", 0.4), color="accent", width=0.8)


STOPS = [
    (1.0, stack, ["Weak but", "many"]),
    (3.0, two_waters, ["The hydrogen", "bond"]),
    (5.2, ladder_open, ["DNA holds", "and opens"]),
    (7.4, plus_minus, ["Charge"]),
    (9.3, fit, ["Van der", "Waals"]),
    (11.2, bead, ["The push of", "water"]),
]


@figure("f2-05-chapter-map", size=(w(0.9), 2.3), aspect="auto",
        alt="A path with six stops, left to right, each with a small icon. Weak but many, a stack of small bonds. The"
            " hydrogen bond, two circles joined by a dotted line. DNA holds and opens, a short ladder half unzipped."
            " Charge, a plus and a minus sign. Van der Waals, two shapes that fit closely. The push of water on oil, a"
            " bead of oil.")
def chapter_map(c):
    c.path([(0.4, 0), (11.8, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        accent = title[0].startswith("The push")
        c.point((x, 0), color="accent" if accent else "ink", r=2.2)
        icon(c, x, 0.95)
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
