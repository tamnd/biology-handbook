"""F4, Chapter 15, fig:chapter-map. The path of the chapter: the power of a test, the effect size, the four linked
quantities, the power curve, and a sample-size calculation.
"""

from _f4_15 import CODE, normal_pdf, power, w  # noqa: F401
from _f4_page import chapter_map as draw_map
from bhb.figlib import figure
from bhb.figlib import physics as ph

SIZE = (w(0.9), 1.36)


def power_icon(c, x, y):
    base = y - 0.09
    c.segment((x - 0.2, base), (x + 0.2, base), color="muted", width=0.7)
    f = ph.Frame(c, (-5, 5), (0, 0.4), box=(x - 0.2, base, x + 0.2, base + 0.2))
    for mean, color in ((-1.5, "muted"), (1.5, "accent")):
        c.curve(f.fn(normal_pdf(mean, 1.0), mean - 3.2, mean + 3.2, 40), color=color, width=1.0)


def effect_icon(c, x, y):
    c.segment((x - 0.13, y + 0.06), (x + 0.13, y + 0.06), color="muted", width=0.8)
    c.point((x - 0.13, y + 0.06), r=1.8)
    c.point((x + 0.13, y + 0.06), r=1.8, color="accent")
    c.segment((x - 0.17, y - 0.08), (x + 0.17, y - 0.08), width=1.0)


def four_icon(c, x, y):
    c.circle((x, y), 0.14, color="muted", width=0.8)
    for dx, dy in ((0, 0.14), (0.14, 0), (0, -0.14), (-0.14, 0)):
        c.point((x + dx, y + dy), r=1.8, color="accent")


def curve_icon(c, x, y):
    f = ph.Frame(c, (0, 130), (0, 1), box=(x - 0.17, y - 0.12, x + 0.17, y + 0.12))
    c.segment(f(0, 0), f(130, 0), color="muted", width=0.7)
    c.curve([f(n, power(n, 0.5)) for n in range(2, 131, 4)], width=1.1)


def calc_icon(c, x, y):
    c.segment((x - 0.12, y), (x + 0.12, y), width=1.0)
    c.text((x, y + 0.1), "16")
    c.label((x, y - 0.11), r"\delta^2", pos="center", size="footnotesize", color="accent")


STOPS = [
    (power_icon, ["The power of", "a test"]),
    (effect_icon, ["The effect", "size"]),
    (four_icon, ["The four", "quantities"]),
    (curve_icon, ["The power", "curve"]),
    (calc_icon, ["A sample-size", "calculation"]),
]


@figure("f4-15-chapter-map", size=SIZE,
        alt="A path with five stops, left to right, each with a number and a small icon. One, the power of a test,"
            " two overlapping bell curves. Two, the effect size, a gap between two points above a line that stands for"
            " the spread. Three, the four quantities, four dots joined in a ring. Four, the power curve, a rising curve"
            " that levels off near the top. Five, a sample-size calculation, the fraction sixteen over delta squared."
            " The first two stops name the power and the effect size, the third links the four quantities, and the last"
            " two read the link as a curve and as a number.")
def chapter_map(c):
    draw_map(c, *SIZE, STOPS)
