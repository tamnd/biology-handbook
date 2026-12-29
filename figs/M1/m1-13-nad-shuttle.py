"""M1, Chapter 13, fig:m1-13-nad-shuttle. NAD goes round between two enzymes: one fills it, the other empties it."""

from _m1_13 import ENZ, RED, SUB, blob, inch, lines
from bhb.figlib import figure


@figure("m1-13-nad-shuttle", size=(5.29, 2.35),
        alt="Two plum enzymes, left and right, joined by a ring of two arrows. On the left enzyme a piece of sugar"
            " gives a hydrogen with two electrons. The upper arrow carries NADH, the full carrier with a red hydrogen,"
            " to the right. On the right enzyme acetaldehyde becomes ethanol. The lower arrow carries the empty"
            " carrier NAD plus back to the left.")
def draw(c):
    inch(c)
    left, right, y = 1.30, 3.90, 1.0
    blob(c, left, y, 0.66, 0.86, notch="left")
    blob(c, right, y, 0.66, 0.86)
    c.spline([(left + 0.36, y + 0.30), (left + 0.80, y + 0.62), (2.60, y + 0.72), (right - 0.80, y + 0.62),
              (right - 0.36, y + 0.30)], color="ink", width=1.4, arrow="->")
    c.spline([(right - 0.36, y - 0.30), (right - 0.80, y - 0.62), (2.60, y - 0.72), (left + 0.80, y - 0.62),
              (left + 0.36, y - 0.30)], color="ink", width=1.4, arrow="->")
    c.label((2.60, y + 0.67), r"\mathrm{NADH}", pos="below", gap=3)
    c.point((2.98, y + 0.545), color=RED, r=2.6)
    c.label((2.60, y - 0.67), r"\mathrm{NAD^+}", pos="above", gap=3)
    lines(c, (2.60, y), "the carrier", pos="center", color="muted")
    c.spline([(0.62, 1.62), (left - 0.32, 1.42), (left - 0.12, 1.10), (left - 0.12, 0.96), (left - 0.32, 0.60), (0.62, 0.38)],
             color=SUB, width=1.4, arrow="->")
    c.point((left - 0.10, 1.03), color=RED, r=2.6)
    c.spline([(4.58, 1.62), (right + 0.32, 1.42), (right + 0.12, 1.10), (right + 0.12, 0.96), (right + 0.32, 0.60), (4.58, 0.38)],
             color=SUB, width=1.4, arrow="->")
    c.point((right + 0.10, 1.03), color=RED, r=2.6)
    lines(c, (0.52, 1.64), "piece of|sugar", pos="above", color=SUB, gap=2)
    lines(c, (0.52, 0.36), "the same,|a hydride less", pos="below", color=SUB, gap=2)
    lines(c, (4.68, 1.64), "acetaldehyde", pos="above", color=SUB, gap=2)
    lines(c, (4.68, 0.36), "ethanol", pos="below", color=SUB, gap=2)
    lines(c, (left, 1.46), "takes", pos="above", color=ENZ, gap=2)
    lines(c, (right, 1.46), "gives", pos="above", color=ENZ, gap=2)
