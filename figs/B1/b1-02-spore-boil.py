"""B1, Chapter 2, fig:b1-02-spore-boil (section 2). A flask of hay water before and after heat, with an enlarged view of the cells."""

from _b1_02 import broken_rod, flame, flask, lens, rod, spore, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 2.65
NECK = [(0, 0.985), (0, 1.15), (0, 1.40)]


def base(c, broth="clear", hot=False):
    c.view(-0.62, 0.62, -0.60, 1.86)
    q = flask(c, 0, 1.25, 0.33, neck=NECK, broth=broth, level=-0.05)
    c.polygon(q([(-0.17, 1.24), (0.17, 1.24), (0.20, 1.56), (-0.20, 1.56)]), fill="white", color="ink", width=0.9)
    if hot:
        for m in (-1, 1):
            flame(c, 0.40 * m, 0.72, 0.30)
    lens(c, (0, 1.06), 0, 0, 0.56)


@figure("b1-02-spore-boil", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four panels of the same flask of hay water, with a round enlarged view of what is in it. a, before: three rods, and one small oval spore with thick "
            "coats. b, boiled: the rods are broken and pale, the spore is whole. c, next day: the spore has opened and a rod grows out of it, beside two more "
            "rods. d, heated again: all rods are broken, and no spore is left.")
def strip(a, b, d, e):
    three = ((-0.18, 0.27, 20), (0.20, 0.06, 65), (-0.24, -0.12, -35))
    base(a)
    for x, y, t in three:
        rod(a, x, y, 0.36, 0.115, t)
    spore(a, 0.06, -0.33, 0.12, 10)
    a.caption = "before"
    base(b, hot=True)
    for x, y, t in three:
        broken_rod(b, x, y, 0.36, 0.115, t)
    spore(b, 0.06, -0.33, 0.12, 10)
    b.caption = "boiled"
    base(d, "cloudy")
    rod(d, 0.13, -0.17, 0.34, 0.115, 55)
    # the coat, open like a shell
    import numpy as np

    from bhb.figlib.bio import shape as sh
    t = np.radians(np.linspace(75, 395, 40) + 10)
    shell = np.stack([0.13 * np.cos(t), 0.095 * np.sin(t)], axis=1)
    d.path(sh.place(shell, (0.04, -0.31), 10), color="ink", width=2.6)
    rod(d, -0.22, 0.22, 0.36, 0.115, 25)
    rod(d, 0.22, 0.26, 0.36, 0.115, -30)
    d.caption = "next day"
    base(e, hot=True)
    for x, y, t in ((-0.22, 0.22, 25), (0.22, 0.26, -30), (0.10, -0.20, 55)):
        broken_rod(e, x, y, 0.36, 0.115, t)
    e.caption = "heated again"
