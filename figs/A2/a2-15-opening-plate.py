"""A2, Chapter 15, fig:a2-15-opening-plate. The print of a newborn's foot and one egg cell, both in true size: the picture is drawn in inches,
so 7.9 cm are 3.11 units, and the egg cell of 0.1135 mm has the radius 0.00223."""

from _a2_15 import FAINT, GREY, closed, line, oval, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
L = 7.9 / 2.54
EGG = 0.01135 / 2.54 / 2


@figure("a2-15-opening-plate", size=(W, H), aspect="equal",
        alt="A sheet of paper with the ink print of a newborn's left foot, a sole with five toes. A line beside it marks its length, 7.9 centimetres. "
            "At the left, inside a large empty circle, stands one tiny dot. A thin line leads to it with the words: one egg cell, 0.11 millimetres. "
            "An arrow leads from the dot to the foot with the words: about 268 days.")
def plate(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.03, 0.03, W - 0.03, H - 0.03, 0.06, fill=FAINT, color="muted", width=0.8)
    x, y = 3.62, 0.22
    sole = [(0.00, 0.00), (0.27, 0.10), (0.38, 0.38), (0.33, 0.80), (0.27, 1.20), (0.34, 1.62), (0.50, 2.02), (0.55, 2.32), (0.42, 2.55),
            (0.12, 2.56), (-0.20, 2.44), (-0.46, 2.22), (-0.58, 1.92), (-0.55, 1.50), (-0.47, 1.00), (-0.42, 0.55), (-0.33, 0.18)]
    c.polygon(closed([(x + u, y + v) for u, v in sole]), fill=GREY, color=None)
    for u, v, a, b, tilt in ((0.38, L - 0.235, 0.17, 0.235, -6), (0.07, 2.735, 0.11, 0.15, 4), (-0.165, 2.64, 0.10, 0.135, 12), (-0.375, 2.50, 0.092, 0.12, 22), (-0.555, 2.315, 0.085, 0.108, 34)):
        c.polygon(oval(x + u, y + v, a, b, tilt=tilt), fill=GREY, color=None)
    for pts in ([(-0.50, 1.86), (-0.10, 1.98), (0.30, 1.90), (0.50, 2.06)], [(-0.38, 1.44), (-0.12, 1.52), (0.12, 1.46)], [(-0.30, 0.62), (0.0, 0.70), (0.26, 0.62)],
                [(-0.44, 2.10), (-0.12, 2.24), (0.10, 2.22)], [(-0.36, 1.05), (-0.16, 1.16), (0.12, 1.10)]):
        line(c, *((x + u, y + v) for u, v in pts), color=FAINT, width=1.1)
    m = 4.42
    c.segment((m, y), (m, y + L), color="ink", width=0.8)
    for v in (y, y + L):
        c.segment((m - 0.07, v), (m + 0.07, v), color="ink", width=0.8)
    say(c, m + 0.09, y + L / 2, "7.9 cm", pos="right")
    ex, ey = 1.02, 1.55
    c.circle((ex, ey), 0.62, fill="white", color="muted", width=0.9)
    c.circle((ex, ey), EGG, fill="ink", color=None)
    c.segment((ex - 0.30, 2.42), (ex - 0.02, ey + 0.06), color="ink", width=0.6)
    say(c, ex - 0.10, 2.74, "one egg cell,")
    say(c, ex - 0.10, 2.55, "0.11 mm")
    c.arrow((1.76, ey), (2.86, ey), color="accent", width=1.6)
    say(c, 2.27, ey + 0.32, "about")
    say(c, 2.27, ey + 0.14, "268 days")
