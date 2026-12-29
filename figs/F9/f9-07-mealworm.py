"""F9, Chapter 7, fig:f9-07-mealworm. Chromosomes of Tenebrio molitor after the counts of Stevens (1905)."""

from _f9_07 import CODE, rod, w, words  # noqa: F401
from bhb.figlib import figure


def cell(c, x, y, rx, ry, large, small, cols):
    c.spline([(x - rx, y), (x - 0.72 * rx, y + 0.74 * ry), (x, y + ry), (x + 0.72 * rx, y + 0.74 * ry), (x + rx, y),
              (x + 0.72 * rx, y - 0.74 * ry), (x, y - ry), (x - 0.72 * rx, y - 0.74 * ry)], color="ink", width=1.0,
             closed=True, fill="white")
    n = large + small
    rows = (n + cols - 1) // cols
    for k in range(n):
        i, j = divmod(k, cols)
        xx = x + 0.27 * (j - (cols - 1) / 2)
        yy = y - 0.58 * (i - (rows - 1) / 2)
        if k < large:
            rod(c, xx, yy, 0.46, wd=0.15)
        else:
            rod(c, xx, yy - 0.12, 0.2, wd=0.15, fill="accent")


@figure("f9-07-mealworm", size=(w(1), 3.0), aspect="equal",
        alt=("Left: a male cell with 19 large grey rods and one small red rod. Arrows lead to two kinds of "
             "sperm: ten large rods, or nine large and the small one. Each meets an egg with ten large rods. "
             "Right: a female cell with 20 large rods, and a male cell with 19 large rods and one small red "
             "rod."))
def mealworm(c):
    c.view(0, 15.87, 0, 9.0)
    for x, t in ((1.75, "male cell"), (6.05, "sperm"), (9.7, "egg"), (13.9, "young")):
        c.text((x, 8.5), "\\strut " + t, pos="center", size="footnotesize", color="mutedtext")
    cell(c, 1.75, 4.5, 1.6, 1.3, 19, 1, 10)
    words(c, 1.75, 2.75, ["19 large, 1 small"], color="ink")
    for y, small, who in ((6.6, 0, "female"), (2.4, 1, "male")):
        c.arrow((3.4, 4.5 + (0.35 if y > 4 else -0.35)), (4.75, y + (-0.55 if y > 4 else 0.55)), color="muted", width=1.2)
        cell(c, 6.05, y, 1.05, 0.95, 10 - small, small, 5)
        c.spline([(7.05, y), (7.4, y + 0.14), (7.75, y - 0.1), (8.1, y + 0.05)], color="ink", width=0.9)
        cell(c, 9.7, y, 1.25, 1.2, 10, 0, 5)
        c.arrow((11.15, y), (12.05, y), color="muted", width=1.2)
        cell(c, 13.9, y, 1.6, 1.3, 20 - small, small, 10)
        words(c, 13.9, y - 1.75, [who], color="ink")
        words(c, 6.05, y - 1.4, ["9 large, 1 small" if small else "10 large"], color="ink")
        words(c, 9.7, y - 1.65, ["10 large"], color="ink")
