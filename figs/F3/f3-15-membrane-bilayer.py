"""F3, Chapter 15, fig:membrane-bilayer. The shape of the lipid, not a special bond, builds the sheet."""

from _f3_15 import w
from bhb.figlib import figure

ALT = "On the left, one phospholipid drawn as a round head labelled charged head, mixes with water, joined to two wavy tails labelled greasy tails, water pushes them away. In the middle, many of these molecules arranged in a double row: heads pointing out to the left and right where water is drawn as small dots, and tails meeting in the middle away from water, labelled the bilayer, two molecules thick. On the right, a small closed loop of the same double row, labelled a cell membrane is a closed bilayer. A caption reads the shape of the lipid, not a special bond, builds the sheet: tails hide from water, heads face it."


def lipid(c, cx, cy, up=True, s=1.0):
    """A phospholipid: a round head and two wavy tails, pointing up or down."""
    d = 1 if up else -1
    c.circle((cx, cy), 0.12 * s, color="accent", width=0.9, fill="white")
    for dx in (-0.06, 0.06):
        c.spline([(cx + dx, cy - d * 0.12 * s), (cx + dx + 0.04 * d, cy - d * 0.4 * s),
                  (cx + dx - 0.04 * d, cy - d * 0.7 * s)], color="ink", width=0.8)


@figure("f3-15-membrane-bilayer", size=(w(0.95), 2.8), aspect="auto", alt=ALT)
def membrane_bilayer(c):
    # left: one phospholipid
    lipid(c, 0.8, 4.4, up=False, s=1.6)
    c.text((0.8, 4.75), "charged head, mixes with water", pos="center", size="scriptsize", color="mutedtext")
    c.text((0.8, 3.1), "greasy tails, water pushes them away", pos="center", size="scriptsize", color="mutedtext")
    # middle: a bilayer, double row
    x0 = 2.8
    for k in range(8):
        x = x0 + 0.3 * k
        lipid(c, x, 4.2, up=False, s=1.0)   # top row, heads up (drawn down toward middle)
        lipid(c, x, 3.4, up=True, s=1.0)    # bottom row
    # water dots above and below
    for k in range(10):
        c.point((x0 + 0.24 * k, 4.75), color="muted", r=1.2)
        c.point((x0 + 0.24 * k, 2.85), color="muted", r=1.2)
    c.text((x0 + 1.05, 2.45), "the bilayer, two molecules thick", pos="center", size="scriptsize", color="ink")
    # right: a closed loop
    import math
    cx, cy, R = 6.6, 3.8, 0.55
    for k in range(14):
        a = 2 * math.pi * k / 14
        px, py = cx + R * math.cos(a), cy + R * math.sin(a)
        c.point((px, py), color="accent", r=1.6)
        c.segment((px, py), (cx + (R + 0.18) * math.cos(a), cy + (R + 0.18) * math.sin(a)),
                  color="ink", width=0.6)
        c.point((cx + (R - 0.22) * math.cos(a), cy + (R - 0.22) * math.sin(a)), color="accent", r=1.6)
    c.text((cx, cy - 1.0), "a closed bilayer, a cell membrane", pos="center", size="scriptsize", color="ink")
    c.text((3.4, 2.0), "the shape of the lipid, not a special bond, builds the sheet: tails hide from water, heads face it",
           pos="center", size="scriptsize", color="mutedtext")
