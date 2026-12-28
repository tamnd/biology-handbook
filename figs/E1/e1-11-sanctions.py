"""E1, Chapter 11, fig:e1-11-sanctions (05-partners-who-are-not-kin.md), the strip of mech:e1-11-sanctions. A root of a
soybean with one nodule in four steps. Not to scale; a nodule holds many millions of bacteria."""

import math

from _e1_11 import CODE, FAINT, PALE, box, sheet, w, words  # noqa: F401
from bhb.figlib import figure

PANELS = 4
P = 3.35            # the width of a panel
MID, LOW = P / 2 + 0.15, 2.75


def dots(c, x, y, r, n, seed=0.0):
    """n bacteria spread evenly in a disc."""
    for k in range(n):
        q, t = r * math.sqrt((k + 0.5) / n), 2.39996 * k + seed
        c.point((x + q * math.cos(t), y + q * math.sin(t)), color="accent", r=1.6)


@figure("e1-11-sanctions", size=(w(1), 7.0 / 2.54), aspect="equal",
        alt="Four panels from left to right, each with a piece of root and a round nodule. Panel a, a nodule forms: a few"
            " dots inside a small nodule. Panel b, a fair exchange: a large nodule with many dots; an arrow marked"
            " nitrogen goes to the root and an arrow marked sugar comes from it, and a wide arrow marked oxygen goes in."
            " Panel c, no nitrogen: the arrow of nitrogen is missing and the arrow of oxygen is thin. Panel d, fewer"
            " young: a nodule with fewer dots, some of which leave into the soil.")
def sanctions(c):
    sheet(c, 13.4, 7.0)
    names = ("(a)~a nodule forms", "(b)~a fair exchange", "(c)~no nitrogen", "(d)~fewer young")
    assert len(names) == PANELS
    for k, name in enumerate(names):
        x0, x = k * P, k * P + MID
        words(c, x0 + 0.05, 6.65, name, pos="right")
        if k:
            c.segment((x0, 0.2), (x0, 6.2), color="light", width=0.9)
        box(c, x0 + 0.2, 5.2, x0 + P - 0.2, 5.85, fill=PALE, width=0.9)
        words(c, x, 5.52, "root")
        r = 0.62 if k == 0 else 1.02
        y = 4.62 if k == 0 else LOW
        if k:
            for s in (-1, 1):
                c.path([(x + s * 0.4, 5.2), (x + s * 0.36, 4.4), (x + s * 0.42, y + 0.93)], width=0.9)
        c.circle((x, y), r, fill=FAINT, width=1.1)
        if k == 0:
            dots(c, x, y, 0.42, 6)
        elif k == 3:
            dots(c, x, y, 0.8, 14)
        else:
            dots(c, x, y, 0.84, 38)
    b, cc, d = P + MID, 2 * P + MID, 3 * P + MID
    c.arrow((b - 0.17, 3.95), (b - 0.17, 5.1), width=1.6, color="accent")
    c.arrow((b + 0.17, 5.1), (b + 0.17, 3.95), width=1.6)
    words(c, b - 0.4, 4.65, "nitrogen", pos="left", color="accent")
    words(c, b + 0.4, 4.65, "sugar", pos="right")
    c.arrow((cc + 0.17, 5.1), (cc + 0.17, 3.95), width=1.6)
    words(c, cc + 0.4, 4.65, "sugar", pos="right")
    for x, wide in ((b, 4.5), (cc, 0.9)):
        c.arrow((x, 0.85), (x, 1.68), width=wide)
        words(c, x, 0.5, "oxygen")
    for a, b_ in ((-0.55, 0.95), (0.0, 0.8), (0.55, 0.95)):
        c.arrow((d + 0.72 * a, 1.72 + abs(a) * 0.35), (d + a * 1.35, b_ + 0.17), width=0.9)
        c.point((d + a * 1.45, b_ + 0.03), color="accent", r=1.6)
    words(c, d, 0.35, "soil")
