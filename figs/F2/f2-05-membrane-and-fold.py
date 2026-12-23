"""F2, Chapter 5, fig:membrane-and-fold. The hydrophobic effect at work: a protein folds with its oily parts in the
core (left), and membrane molecules line up tails inward into a double sheet (right)."""

import math

from _f2_05 import CODE, WATER, w  # noqa: F401
from bhb.figlib import figure, tint

OIL = "membrane"
PROT = "protein"


def lipid(c, x, y, up):
    s = 1 if up else -1
    c.circle((x, y), 0.14, fill=tint("signal", 0.4), color="signal", width=0.6)
    for dx in (-0.06, 0.06):
        c.segment((x + dx, y - s * 0.14), (x + dx, y - s * 0.62), color=OIL, width=0.9)


@figure("f2-05-membrane-and-fold", size=(w(0.95), 2.6), aspect="auto",
        alt="Two drawings. On the left a protein chain folded into a blob, with its oily parts shaded and gathered in"
            " the core and its water-friendly parts on the outer surface facing the surrounding water. On the right a"
            " cell membrane: two rows of molecules, each with a round head and two tails, arranged tails inward and"
            " heads outward in a double sheet, with water on both sides.")
def membrane_and_fold(c):
    # left: folded protein
    cen = (1.9, 1.7)
    outline = [(cen[0] + (1.25 + 0.18 * math.sin(3 * a)) * math.cos(a),
                cen[1] + (1.25 + 0.18 * math.sin(3 * a)) * math.sin(a)) for a in
               [i * math.pi / 18 for i in range(37)]]
    c.spline(outline, color=PROT, width=1.1, closed=True)
    c.circle(cen, 0.75, fill=tint(OIL, 0.4), color=None)
    c.text(cen, "oily core", pos="center", size="footnotesize", color="mutedtext")
    for k in range(14):
        a = 2 * math.pi * k / 14
        p = (cen[0] + 1.42 * math.cos(a), cen[1] + 1.42 * math.sin(a))
        c.circle(p, 0.06, fill=tint(WATER, 0.5), color=WATER, width=0.3)
    c.text((1.9, -0.4), "folded protein", pos="below", size="footnotesize", color="mutedtext")

    # right: bilayer
    x0 = 5.3
    for i in range(14):
        x = x0 + i * 0.3
        lipid(c, x, 2.2, up=True)
        lipid(c, x, 1.2, up=False)
    # water dots above and below
    for i in range(14):
        x = x0 + i * 0.3
        c.circle((x, 2.75), 0.06, fill=tint(WATER, 0.5), color=WATER, width=0.3)
        c.circle((x, 0.65), 0.06, fill=tint(WATER, 0.5), color=WATER, width=0.3)
    c.text((x0 + 2.0, 2.95), "water", pos="above", size="footnotesize", color="mutedtext")
    c.text((x0 + 2.0, -0.4), "cell membrane", pos="below", size="footnotesize", color="mutedtext")
