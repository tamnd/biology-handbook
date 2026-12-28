"""F4, Chapter 11, fig:chapter-map. The path of the chapter: the t as signal over noise, how the t is built, the t
curve against the normal, a worked comparison by hand, and the paired test for matched units.
"""

from _f4_11 import CODE, normal_pdf, t_pdf, w  # noqa: F401
from bhb.figlib import figure, tint

S = 1.6          # the icons are drawn in a circle of radius 0.33, then made this much larger


def gap_icon(c, x, y):
    for dy in (-0.12, -0.05, -0.19):
        c.point((x - S * 0.15, y + S * dy), r=1.0)
    for dy in (0.12, 0.05, 0.19):
        c.point((x + S * 0.15, y + S * dy), r=1.0)
    c.segment((x - S * 0.24, y - S * 0.12), (x - S * 0.06, y - S * 0.12), width=0.9)
    c.segment((x + S * 0.06, y + S * 0.12), (x + S * 0.24, y + S * 0.12), width=0.9)


def fraction_icon(c, x, y):
    c.segment((x - S * 0.22, y), (x + S * 0.22, y), width=1.1)                 # the fraction bar
    c.segment((x - S * 0.12, y + S * 0.13), (x - S * 0.02, y + S * 0.13), width=0.9)   # the gap on top
    c.segment((x + S * 0.02, y + S * 0.13), (x + S * 0.12, y + S * 0.13), width=0.9)
    c.segment((x - S * 0.14, y - S * 0.12), (x + S * 0.14, y - S * 0.12), color="muted", width=2.2)  # the spread below


def tcurve_icon(c, x, y):
    ts = [k / 10 for k in range(-35, 36)]
    for f, style in ((normal_pdf, dict(width=1.0)),
                     (lambda t: t_pdf(t, 2), dict(width=1.0, dash="densely dashed", color="accent"))):
        c.path([(x + S * 0.075 * t, y + S * (0.85 * f(t) - 0.16)) for t in ts], **style)


def grid_icon(c, x, y):
    for dx in (-0.1, 0.1):
        c.segment((x + S * dx, y - S * 0.16), (x + S * dx, y + S * 0.16), color="muted", width=0.7)
    for dy in (-0.08, 0.08):
        c.segment((x - S * 0.2, y + S * dy), (x + S * 0.2, y + S * dy), color="muted", width=0.7)
    for dx in (-0.18, 0.0, 0.18):
        for dy in (-0.14, 0.0, 0.14):
            c.point((x + S * dx, y + S * dy), r=0.7)


def pair_icon(c, x, y):
    c.segment((x - S * 0.14, y - S * 0.1), (x + S * 0.14, y + S * 0.1), width=0.9)
    c.point((x - S * 0.14, y - S * 0.1), r=1.3)
    c.point((x + S * 0.14, y + S * 0.1), r=1.3)


STOPS = [
    (gap_icon, "1", ["Signal over", "noise"]),
    (fraction_icon, "2", ["Build", "the t"]),
    (tcurve_icon, "3", ["The t", "curve"]),
    (grid_icon, "4", ["A worked", "comparison"]),
    (pair_icon, "5", ["Pairing"]),
]


@figure("f4-11-chapter-map", size=(w(0.9), 2.1),
        alt="A path with five stops, left to right, each with a number and a small icon. One, signal over noise, two"
            " short columns of points with a gap between their means. Two, build the t, a fraction bar with a gap on"
            " top and a spread below. Three, the t curve, a solid normal bell and a dashed t curve that is lower"
            " in the middle and fatter in the tails. Four, a worked comparison, a small grid of"
            " numbers. Five, pairing, two points joined by a short line. The first stops build the statistic, the"
            " middle draws its curve, and the last two use it.")
def chapter_map(c):
    c.path([(0.2, 0), (9.8, 0)], color="muted", width=1.2, arrow="->")
    for k, (icon, num, title) in enumerate(STOPS):
        x = 1.0 + 2.0 * k
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 1.12), 0.33 * S, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 1.12)
        c.text((x, 0.1), num, pos="above", size="footnotesize", color="mutedtext")
        for j, words in enumerate(title):
            c.text((x, -0.12 - 0.34 * j), words, pos="below", size="footnotesize")
