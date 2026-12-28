"""F2, Chapter 5, fig:charge-screening. Two opposite charges in empty space (left) pull strongly; the same two in
water (right), each wrapped in a shell of water molecules, pull about one eightieth as hard."""

from _f2_05 import CODE, w, water_molecule
from bhb.figlib import figure, tint


def ion(c, x, sign):
    col = "signal" if sign == "+" else "dna"
    c.circle((x, 0), 0.17, fill=tint(col, 0.6), color=col, width=1.0)
    c.text((x, 0), sign)


def shell(c, x, sign, n=7, far=0.38):
    """Waters around an ion at x: the oxygens towards a positive ion, the hydrogens towards a negative one."""
    import math
    for k in range(n):
        deg = 360 * k / n + (180 if sign == "+" else 0)
        a = math.radians(deg)
        water_molecule(c, (x + far * math.cos(a), far * math.sin(a)), r=0.062, charges=False,
                       angle=deg + (0 if sign == "+" else 180))


@figure("f2-05-charge-screening", size=(w(0.9), 1.9),
        alt="On the left, a positive ion and a negative ion in empty space, joined by a thick arrow marked strong"
            " pull. On the right, the same two ions in water. Each ion is surrounded by a shell of small bent water"
            " molecules that turn their opposite ends toward the ion. The arrow between the two ions is now thin,"
            " marked weak pull, about one eightieth.")
def charge_screening(c):
    # left: in empty space, strong pull
    ion(c, 0, "+")
    ion(c, 1.35, "\u2212")
    c.path([(0.22, 0), (1.13, 0)], color="accent", width=2.6, arrow="<->")
    c.text((0.675, 0.12), "strong pull", pos="above", color="accent")
    c.text((0.675, -0.62), "in empty space", pos="below", color="mutedtext")
    # right: in water, weak pull
    for x, sign in ((2.6, "+"), (4.2, "\u2212")):
        ion(c, x, sign)
        shell(c, x, sign)
    c.path([(3.14, 0), (3.66, 0)], color="accent", width=0.7, arrow="<->")
    c.text((3.4, 0.58), "weak pull, about 1/80", pos="above", color="accent")
    c.text((3.4, -0.62), "in water", pos="below", color="mutedtext")
