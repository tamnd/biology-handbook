"""F11, Chapter 8, fig:partners. Partners from one litter go to two groups, and the rule (1 - r) n of the chapter."""

from _f11_08 import CODE, hx, inch, mid, mouse, nest, oval, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("f11-08-partners", size=(w(1), 2.95), aspect="equal",
        alt="Two panels. Panel a: four litters, drawn as four nests with two mouse shapes each. From each nest one "
            "mouse goes up to a shelf with a lamp and one goes down to a dark shelf. Panel b: a graph. The horizontal "
            "axis is the correlation r between partners from 0 to 1. The vertical axis is the animals needed for each "
            "40 independent animals, from 0 to 40. A straight line falls from 40 at r = 0 to 0 at r = 1. Dots mark 40 "
            "at 0, 32 at 0.2, 24 at 0.4, 16 at 0.6 and 8 at 0.8.")
def partners(c):
    inch(c)
    # panel a
    words(c, 0.0, 2.85, "(a)~four litters, two groups")
    for y, fill in ((2.0, hx("FFFBEA")), (0.28, tint("ink", 0.72))):
        c.path([(0.02, y), (2.5, y), (2.5, y + 0.55), (0.02, y + 0.55)], closed=True, color="ink", width=0.9, fill=fill)
    c.path([(1.8, 2.55), (2.0, 2.55), (2.08, 2.46), (1.72, 2.46)], closed=True, color="ink", width=0.8,
           fill=hx("F4C95D"))
    for k in range(4):
        x = 0.34 + 0.615 * k
        nest(c, x, 1.27, 0.75)
        for d in (-1, 1):
            c.path(oval(x + d * 0.1, 1.45, 0.075, 0.045), closed=True, color="ink", width=0.6, fill=tint("series2", 0.55))
        c.arrow((x, 1.53), (x, 1.96), color="ink", width=1.0)
        c.arrow((x, 1.23), (x, 0.88), color="ink", width=1.0)
        mouse(c, x + 0.02, 2.03, 0.62)
        mouse(c, x + 0.02, 0.31, 0.62)
    words(c, 0.08, 2.43, "light at night")
    words(c, 0.08, 0.71, "dark nights")
    mid(c, 1.26, 0.12, "a coin decides which one")
    # panel b
    x0, y0, wide, high = 3.18, 0.5, 1.95, 1.72
    words(c, 2.72, 2.85, ("(b)~animals needed for each", "40 independent ones"))
    for v in (10, 20, 30, 40):
        c.segment((x0, y0 + high * v / 40), (x0 + wide, y0 + high * v / 40), color=tint("muted", 0.6), width=0.5)
    for v in (0, 10, 20, 30, 40):
        c.text((x0 - 0.05, y0 + high * v / 40), str(v), pos="left", size="footnotesize")
    for v in (0, 0.2, 0.4, 0.6, 0.8, 1):
        c.segment((x0 + wide * v, y0), (x0 + wide * v, y0 - 0.05), color="ink", width=0.8)
        mid(c, x0 + wide * v, y0 - 0.15, f"{v:g}")
    c.segment((x0, y0), (x0 + wide, y0), color="ink", width=1.0)
    c.segment((x0, y0), (x0, y0 + high), color="ink", width=1.0)
    c.segment((x0, y0 + high), (x0 + wide, y0), color="series2", width=2.0)
    for r in (0, 0.2, 0.4, 0.6, 0.8):
        n = 40 * (1 - r)
        c.circle((x0 + wide * r, y0 + high * n / 40), 0.045, color="ink", width=0.9, fill=tint("series2", 0.4))
        words(c, x0 + wide * r + 0.08, y0 + high * n / 40 + (0.11 if n > 10 else 0.03), f"{n:.0f}")
    mid(c, x0 + wide / 2, 0.12, "correlation r of partners")
