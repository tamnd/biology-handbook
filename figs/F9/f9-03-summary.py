"""F9, Chapter 3, fig:f9-03-summary. The chapter in four pictures. Not to scale."""

import math

from _f9_03 import CODE, animal, chair, cup, lens_plate, microscope, rect, scatter, sheet, w  # noqa: F401
from bhb.figlib import figure, tint


def cone(c, x, y, r):
    c.circle((x, y), r, color="ink", width=1.0, fill="white")
    half = [(x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t))) for t in range(-115, 36, 10)]
    c.polygon([(x, y)] + half, fill=tint("ink", 0.35), color=tint("ink", 0.35), width=0.2)
    c.circle((x, y), r, color="ink", width=1.0)
    c.circle((x, y), 0.05, color="ink", width=0.4, fill="ink")


def lamp(c, x, y, tx, ty):
    d = math.hypot(tx - x, ty - y)
    ux, uy = (tx - x) / d, (ty - y) / d
    for s in (-0.28, 0, 0.28):
        a = (x + 0.42 * ux - s * uy, y + 0.42 * uy + s * ux)
        c.arrow(a, (a[0] + 1.0 * ux, a[1] + 1.0 * uy), color="muted", width=0.9)
    c.circle((x, y), 0.3, color="ink", width=1.0, fill=tint("ink", 0.88))
    c.spline([(x, y + 0.2), (x + 0.1, y - 0.02), (x, y - 0.14), (x - 0.1, y - 0.02)], closed=True, fill="ink", color="ink", width=0.4)


@figure("f9-03-summary", size=(w(1), 3.55), panels=4, cols=2, aspect="equal",
        alt="Panel a, 1665: two lamps shine on a small cone, and an arrow leads to its drawing. Panel b, 1676: a "
            "cup, and three round fields with no, few and many dots. Panel c, 1677: a signed sheet, a red animal "
            "and a microscope. Panel d, after 1723: a small lens in a plate beside an empty chair.")
def summary(a, b, c, d):
    for p in (a, b, c, d):
        p.view(0, 7.8, 0, 4.5)
    lamp(a, 0.7, 3.8, 2.5, 2.0)
    lamp(a, 0.7, 0.5, 2.5, 2.0)
    cone(a, 2.75, 2.1, 0.62)
    a.arrow((3.7, 2.1), (4.7, 2.1), color="accent", width=1.8)
    rect(a, 5.0, 0.95, 7.3, 3.25, width=1.2)
    cone(a, 6.15, 2.1, 0.62)
    cup(b, 3.9, 0.15, 1.35)
    for k, n in enumerate((0, 4, 34)):
        x, y, r = 1.5 + 2.4 * k, 3.25, 0.98
        b.circle((x, y), r, color="ink", width=1.1, fill="white")
        for px, py in scatter(n, lambda u, v: math.hypot(u, v) < r - 0.14, 0.22 if n > 9 else 0.5, 6, (-r, r, -r, r)) if n else []:
            b.circle((x + px, y + py), 0.06, color="accent", width=0.3, fill="accent")
    for k in (0, 1):
        b.arrow((2.52 + 2.4 * k, 3.25), (2.9 + 2.4 * k, 3.25), color="ink", width=1.0)
    sheet(c, 1.5, 2.25, 2.0, 2.7, lines=5)
    animal(c, 4.05, 2.25, 20, r=0.36)
    microscope(c, 6.3, 2.2, 1.35)
    lens_plate(d, 2.4, 2.2, 1.35)
    chair(d, 5.4, 1.75, 1.5)
    a.caption, b.caption, c.caption, d.caption = "1665: many lights", "1676: some days", "1677: papers and eyes", "after 1723: few look"
