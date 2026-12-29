"""E4, Chapter 6, fig:e4-06-kimberella-feeding (05-scratches-in-the-mat.md). Kimberella: the print with its scratches, and a restored animal.

Redrawn in our own outline after the descriptions of Fedonkin and Waggoner (1997), Fedonkin, Simonetta and Ivantsov (2007) and
Gehling, Runnegar and Droser (2014). A body of 10 cm, 4.3 cm wide."""

import numpy as np

from _e4_06 import CODE, FOUND, RESTORED, SAND, curve, kimberella, lead, oval, rake, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
CM = 0.165


@figure("e4-06-kimberella-feeding", size=(W, H), aspect="equal",
        alt="Two pictures one above the other. Above, seen from above on sandstone: an oval print with a frilled rim and a smooth middle, and at its right four fans of paired scratches"
            " in a row, each fan open to the right. Below, the restored animal from the side on the sea floor: a low rounded back over a frilled foot, a thin arm that reaches to the"
            " right and rakes a dark mat, and an arrow to the left for its way backwards. A bar shows 5 cm.")
def feeding(c):
    c.view(0, W, 0, H)
    # (a) from above
    c.polygon([(0.05, 1.98), (0.1, 2.7), (0.04, H - 0.04), (2.7, H - 0.07), (W - 0.05, H - 0.03), (W - 0.1, 2.7), (W - 0.03, 1.95), (2.5, 1.99)], fill=SAND, color="ink", width=0.8)
    s = 10 * CM
    kimberella(c, 1.35, 2.72, s, turn=-90, fill=FOUND, inner=tint("muted", 0.25), neck=False)
    for k, (x, dy, t) in enumerate(((1.86, 0.02, 0), (2.5, -0.07, -5), (3.14, 0.05, 4), (3.78, -0.02, -3))):
        rake(c, x, 2.72 + dy, 0.86, turn=-90 + t, n=6, spread=70, gap=0.5, width=0.7)
    say(c, 0.2, 3.28, "(a)~found, from above", pos="right")
    # (b) from the side
    y = 0.62
    c.polygon([(0.05, 0.36), (W - 0.05, 0.36), (W - 0.05, y), (0.05, y)], fill=SAND, color=None)
    r = sh.rng("e4-06-mat")
    xs = np.linspace(0.05, W - 0.05, 120)
    high = 0.045 + 0.012 * r.uniform(-1, 1, 120)
    high[(xs > 2.62) & (xs < 4.7)] *= 0.25
    c.polygon([*zip(xs, y + high, strict=True), (W - 0.05, y - 0.03), (0.05, y - 0.03)], fill=tint("series3", 0.2), color=None)
    c.segment((0.05, y - 0.03), (W - 0.05, y - 0.03), color="ink", width=0.7)
    x0 = 0.95
    arm = curve([(x0 + 1.35, y + 0.2), (x0 + 1.55, y + 0.33), (x0 + 1.82, y + 0.3), (x0 + 2.05, y + 0.06)], n=10)
    c.polygon(sh.tube(arm, np.linspace(0.12, 0.06, len(arm))), fill=RESTORED, color="ink", width=0.8, )
    for dx, dy in ((0.06, -0.035), (0.0, -0.045)):
        c.path([tuple(arm[-1]), (arm[-1][0] + dx, y + 0.0 + 0.01)], color="ink", width=1.2)
    foot = [(x0 - 0.06, y + 0.04)] + [(x0 + 1.5 * k / 40 - 0.03, y + 0.17 + 0.022 * np.sin(1.9 * k)) for k in range(41)] + [(x0 + 1.53, y + 0.04)]
    c.polygon(foot, fill=RESTORED, color="ink", width=0.8)
    shell = curve([(x0 + 0.03, y + 0.17), (x0 + 0.16, y + 0.4), (x0 + 0.5, y + 0.56), (x0 + 0.9, y + 0.55), (x0 + 1.25, y + 0.38), (x0 + 1.41, y + 0.17)], n=10)
    c.polygon(shell, fill=tint("membrane", 0.55), color="ink", width=0.9)
    c.arrow((0.78, y + 0.42), (0.2, y + 0.42), color="ink", width=2.0)
    say(c, 0.14, 1.66, "(b)~restored, from the side", pos="right")
    say(c, 3.45, 1.3, "arm")
    lead(c, (3.3, 1.24), (2.86, 0.92))
    say(c, 4.72, 1.3, "mat of microbes")
    lead(c, (4.9, 1.2), (4.98, 0.7))
    c.path([(0.2, 0.16), (0.2 + 5 * CM, 0.16)], color="ink", width=2.0)
    say(c, 0.27 + 5 * CM, 0.16, "5 cm", pos="right")
