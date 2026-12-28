"""A1, Chapter 14, fig:a1-14-bichir (04-from-fin-to-limb.md). Two bichirs that walk on land: one raised in water, one raised on land."""

import numpy as np

from _a1_14 import CODE, MUD, SKIN, curve, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55


def above(c, x, y, swing, reach, ghost):
    """From above with the head to the right. swing is how far the tail goes from the midline, reach how far the fins stand."""
    c.segment((x - 0.1, y), (x + 2.3, y), color="muted", width=0.9, dash="dashed")

    def body(d):
        return curve([(x, y + d * swing), (x + 0.4, y + d * swing * 0.62), (x + 0.85, y - 0.05 * d * swing), (x + 1.3, y - 0.22 * d * swing), (x + 1.75, y - 0.04 * d * swing), (x + 2.12, y)])
    wide = [0.03, 0.12, 0.17, 0.2, 0.21, 0.13]
    k = np.linspace(0, 1, 61)
    if ghost:
        c.polygon(sh.tube(body(-1), np.interp(k, np.linspace(0, 1, 6), wide)), fill=None, color="muted", width=0.8, dash="densely dashed")
    p = body(1)
    for d in (-1, 1):
        root = np.array([x + 1.72, y + 0.09 * d])
        tip = np.array([x + 1.62, y + reach * d])
        fan = [root + (0.05, 0), tip + (0.16, 0.0), tip + (0.08, 0.08 * d), tip + (-0.05, 0.05 * d), tip + (-0.08, -0.03 * d), root + (-0.05, 0)]
        c.polygon(curve(fan, n=6), fill=tint("accent", 0.35), color="ink", width=0.7)
    c.polygon(sh.tube(p, np.interp(k, np.linspace(0, 1, 6), wide)), fill=SKIN, color="ink", width=0.9)
    for d in (-1, 1):
        c.circle((x + 2.05, y + 0.06 * d), 0.016, fill="ink", color=None, n=12)


def side(c, x, y, lift):
    c.polygon([(x - 0.1, y - 0.08), (x + 2.3, y - 0.08), (x + 2.3, y), (x - 0.1, y)], fill=MUD, color=None)
    c.segment((x - 0.1, y), (x + 2.3, y), color="ink", width=0.8)
    p = curve([(x, y + 0.03), (x + 0.4, y + 0.07), (x + 0.85, y + 0.095), (x + 1.3, y + 0.11 + 0.15 * lift), (x + 1.75, y + 0.12 + 0.6 * lift), (x + 2.12, y + 0.11 + lift)])
    k = np.linspace(0, 1, 61)
    # the row of small fins on the back
    for j in range(8):
        q = p[12 + 4 * j]
        c.polygon([q + (0.045, 0.06), q + (-0.045, 0.16), q + (-0.02, 0.05)], fill=tint("membrane", 0.5), color="ink", width=0.5)
    c.polygon(sh.tube(p, np.interp(k, np.linspace(0, 1, 6), [0.03, 0.13, 0.17, 0.2, 0.2, 0.12])), fill=SKIN, color="ink", width=0.9)
    root = p[50] + (0, -0.03)
    c.polygon(curve([root + (0.05, 0), (x + 1.79, y + 0.05), (x + 1.74, y + 0.005), (x + 1.58, y + 0.005), (x + 1.6, y + 0.06), root + (-0.05, 0)], n=6), fill=tint("accent", 0.35), color="ink", width=0.7)
    c.circle(p[57] + (0, 0.03), 0.016, fill="ink", color=None, n=12)


@figure("a1-14-bichir", size=(W, H), aspect="equal",
        alt="Two pictures of a long fish that walks on land. Left, raised in water: from above, the front fins stand far out from the dashed midline and the tail swings wide; in the side view"
            " the head is low. Right, raised on land: the fins are close to the midline, the tail swings little, and the head is held higher. Below stand the numbers of the fishes at the start"
            " and at the end: 38 and 30 in water, 111 and 69 on land.")
def bichir(c):
    c.view(0, W, 0, H)
    m = W / 2
    c.segment((m, 0.1), (m, H - 0.1), color="muted", width=0.8)
    for x, t, swing, reach, lift, n in ((0.15, "raised in water", 0.36, 0.45, 0.0, (38, 30)), (m + 0.17, "raised on land", 0.13, 0.24, 0.19, (111, 69))):
        say(c, x + 1.1, 3.38, "\\textbf{" + t + "}")
        above(c, x, 2.62, swing, reach, True)
        say(c, x + 1.1, 1.95, "from above", color="mutedtext")
        side(c, x, 1.22, lift)
        say(c, x + 1.1, 0.98, "from the side", color="mutedtext")
        say(c, x + 1.1, 0.5, [f"start: {n[0]} fishes", f"end: {n[1]} fishes"])
