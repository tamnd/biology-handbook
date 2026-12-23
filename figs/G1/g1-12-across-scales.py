"""G1, Chapter 12, fig:across-scales. The scales of a chromosome change. At the smallest scale one meiosis shows the
change as a loop or a cross of paired chromosomes; at the scale of a cross it shows as altered ratios or seed that
fails to set; at the largest scale a change in whole sets founds a new kind of plant.
"""

from _g1_12 import CODE, tick, w  # noqa: F401
from bhb.figlib import figure, tint

DARK = tint("ink", 0.45)
LITE = tint("accent", 0.4)
HW = 0.08


def band(c, y):
    c.rounded_rect(0.4, y - 0.8, 9.6, y + 0.8, 0.12, color="light", width=1.0, fill=tint("ink", 0.9))


def small_loop(c, x, y):
    c.rounded_rect(x - 0.55, y - HW, x - 0.15, y + HW, 0.06, color="ink", width=0.8, fill="white")
    c.spline([(x - 0.15, y + HW), (x - 0.02, y + 0.35), (x + 0.02, y + 0.35), (x + 0.15, y + HW)],
             color="ink", width=0.9)
    c.rounded_rect(x + 0.15, y - HW, x + 0.55, y + HW, 0.06, color="ink", width=0.8, fill="white")


def small_cross(c, x, y):
    c.rounded_rect(x - HW, y + 0.1, x + HW, y + 0.5, 0.06, color="ink", width=0.8, fill=DARK)
    c.rounded_rect(x - HW, y - 0.5, x + HW, y - 0.1, 0.06, color="ink", width=0.8, fill=LITE)
    c.rounded_rect(x - 0.5, y - HW, x - 0.1, y + HW, 0.06, color="ink", width=0.8, fill=LITE)
    c.rounded_rect(x + 0.1, y - HW, x + 0.5, y + HW, 0.06, color="ink", width=0.8, fill=DARK)


def offspring_square(c, x, y):
    for i, dx in enumerate((-0.3, 0.0)):
        for j, dy in enumerate((0.25, -0.05)):
            full = not (i == 1 and j == 1)
            c.rounded_rect(x + dx, y + dy, x + dx + 0.22, y + dy + 0.2, 0.02,
                           color="ink", width=0.8, fill="white")
            if not full:
                tick(c, x + dx + 0.11, y + dy + 0.1, ok=False, s=0.07)


def stacked_sets(c, x, y):
    for dy in (0.22, 0.0, -0.22):
        c.rounded_rect(x - 0.45, y + dy - 0.05, x + 0.45, y + dy + 0.05, 0.05,
                       color="ink", width=0.8, fill=DARK)


def wheat_small(c, x, y):
    c.segment((x, y - 0.35), (x, y + 0.4), color="ink", width=0.9)
    for k in range(4):
        yy = y + 0.3 - 0.2 * k
        c.spline([(x, yy), (x + 0.14, yy + 0.08), (x + 0.18, yy), (x, yy)],
                 color="ink", width=0.7, closed=True, fill=tint("accent", 0.35))
        c.spline([(x, yy), (x - 0.14, yy + 0.08), (x - 0.18, yy), (x, yy)],
                 color="ink", width=0.7, closed=True, fill=tint("accent", 0.35))


@figure("g1-12-across-scales", size=(w(1), 3.5), aspect="equal",
        alt="A ladder of three levels, drawn from bottom to top. The lowest level, one meiosis under the microscope,"
            " shows a small loop of paired chromosomes and a small cross of four chromosomes, labelled loops and"
            " crosses when the chromosomes pair. The middle level, one cross counted, shows a square of offspring"
            " with some marked by a cross as missing, labelled changed ratios and half-empty seed. The top level, a"
            " whole species, shows three stacked chromosome sets and a wheat ear, labelled new sets, new kinds of"
            " plant. A note on the right says one change, read at three scales.")
def across_scales(c):
    # bottom: one meiosis
    band(c, 1.3)
    small_loop(c, 1.4, 1.3)
    small_cross(c, 2.7, 1.3)
    c.text((3.4, 1.55), "one meiosis under the microscope:", pos="right", size="footnotesize")
    c.text((3.4, 1.15), "loops and crosses when chromosomes pair",
           pos="right", size="footnotesize", color="mutedtext")

    # middle: one cross counted
    band(c, 3.3)
    offspring_square(c, 1.5, 3.1)
    c.text((3.4, 3.55), "one cross counted:", pos="right", size="footnotesize")
    c.text((3.4, 3.15), "changed ratios and half-empty seed",
           pos="right", size="footnotesize", color="mutedtext")

    # top: a whole species
    band(c, 5.3)
    stacked_sets(c, 1.5, 5.3)
    wheat_small(c, 2.7, 5.3)
    c.text((3.4, 5.55), "a whole species:", pos="right", size="footnotesize")
    c.text((3.4, 5.15), "new sets, new kinds of plant",
           pos="right", size="footnotesize", color="mutedtext")

    c.arrow((0.2, 0.6), (0.2, 6.2), color="muted", width=1.0)
    for k, line in enumerate(("one change,", "read at", "three scales")):
        c.text((10.0, 3.7 - 0.36 * k), line, pos="right", size="footnotesize", color="mutedtext")
