"""F4, Chapter 11, fig:chapter-map. The path of the chapter: the t as signal over noise, how the t is built, the t
curve against the normal, a worked comparison by hand, and the paired test for matched units.
"""

from _f4_11 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def gap_icon(c, x, y):
    for dy in (-0.12, -0.05, -0.19):
        c.point((x - 0.15, y + dy), r=1.0)
    for dy in (0.12, 0.05, 0.19):
        c.point((x + 0.15, y + dy), r=1.0)
    c.segment((x - 0.24, y - 0.12), (x - 0.06, y - 0.12), width=0.9)
    c.segment((x + 0.06, y + 0.12), (x + 0.24, y + 0.12), width=0.9)


def fraction_icon(c, x, y):
    c.segment((x - 0.22, y), (x + 0.22, y), width=1.1)                 # the fraction bar
    c.segment((x - 0.12, y + 0.13), (x - 0.02, y + 0.13), width=0.9)   # the gap on top
    c.segment((x + 0.02, y + 0.13), (x + 0.12, y + 0.13), width=0.9)
    c.segment((x - 0.14, y - 0.12), (x + 0.14, y - 0.12), color="muted", width=2.2)  # the spread below


def tcurve_icon(c, x, y):
    c.spline([(x - 0.26, y - 0.14), (x - 0.1, y - 0.02), (x, y + 0.16), (x + 0.1, y - 0.02),
              (x + 0.26, y - 0.14)], width=1.0)
    c.spline([(x - 0.26, y - 0.08), (x - 0.12, y - 0.04), (x, y + 0.06), (x + 0.12, y - 0.04),
              (x + 0.26, y - 0.08)], width=0.8, dash="dashed", color="muted")


def grid_icon(c, x, y):
    for dx in (-0.1, 0.1):
        c.segment((x + dx, y - 0.16), (x + dx, y + 0.16), color="muted", width=0.7)
    for dy in (-0.08, 0.08):
        c.segment((x - 0.2, y + dy), (x + 0.2, y + dy), color="muted", width=0.7)
    for dx in (-0.18, 0.0, 0.18):
        for dy in (-0.14, 0.0, 0.14):
            c.point((x + dx, y + dy), r=0.7)


def pair_icon(c, x, y):
    c.segment((x - 0.14, y - 0.1), (x + 0.14, y + 0.1), width=0.9)
    c.point((x - 0.14, y - 0.1), r=1.3)
    c.point((x + 0.14, y + 0.1), r=1.3)


STOPS = [
    (1.0, gap_icon, "1", ["Signal over", "noise"]),
    (3.0, fraction_icon, "2", ["Build", "the t"]),
    (5.0, tcurve_icon, "3", ["The t", "curve"]),
    (7.0, grid_icon, "4", ["A worked", "comparison"]),
    (9.0, pair_icon, "5", ["Pairing"]),
]


@figure("f4-11-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, signal over noise, two"
            " short columns of points with a gap between their means. Two, build the t, a fraction bar with a gap on"
            " top and a spread below. Three, the t curve, a bell with a dashed taller bell behind it to show the t"
            " curve sits lower in the middle and fatter in the tails. Four, a worked comparison, a small grid of"
            " numbers. Five, pairing, two points joined by a short line. The first stops build the statistic, the"
            " middle draws its curve, and the last two use it.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
