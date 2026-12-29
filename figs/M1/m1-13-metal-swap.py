"""M1, Chapter 13, fig:m1-13-metal-swap. Carbonic anhydrase II with other metals in the place of zinc."""

import math

from _m1_13 import ENZ, METAL, inch
from bhb.figlib import BACK, figure, tint

BARS = (("zinc", 100, "100"), ("cobalt", 50, "50"), ("manganese", 8, "8"), ("iron", 4, "4"), ("nickel", 2, "2"),
        ("copper", 0, "0"))


@figure("m1-13-metal-swap", size=(5.29, 2.3), panels=2, ratios=(1, 1.35),
        alt="Left: the empty place in the enzyme, three plum arms with ring-shaped ends and a dashed circle between"
            " them; metal ions wait beside it. Right: horizontal bars for the activity with each metal in percent of"
            " the activity with zinc. Zinc 100, cobalt 50, manganese 8, iron 4, nickel 2, copper about 0.")
def draw(a, b):
    inch(a)
    x, y = 0.92, 0.78
    a.spline([(0.0, 0.10), (0.0, 0.95), (0.14, 1.14), (0.30, 0.98), (0.36, 0.42), (0.62, 0.14), (1.22, 0.14), (1.48, 0.42),
              (1.54, 0.98), (1.70, 1.14), (1.84, 0.95), (1.84, 0.10), (1.60, -0.10), (0.24, -0.10)], closed=True,
             color=tint(ENZ, 0.35), width=0.8, fill=tint(ENZ, 0.8), layer=BACK)
    for t in (205, 270, 335):
        ux, uy = math.cos(math.radians(t)), math.sin(math.radians(t))
        px, py = x + 0.34 * ux, y + 0.34 * uy
        a.path([(x + 0.74 * ux, y + 0.74 * uy), (px + 0.1 * ux, py + 0.1 * uy)], color=ENZ, width=2.0)
        a.path([(px + 0.115 * math.cos(math.radians(t + 180 + 72 * k)), py + 0.115 * math.sin(math.radians(t + 180 + 72 * k)))
                for k in range(5)], closed=True, color=ENZ, width=1.1, fill="white")
    a.circle((x, y), 0.155, color="ink", width=1.0, dash="dashed", fill="white")
    for px, py, w in ((0.50, 1.52, "Zn"), (0.92, 1.62, "Co"), (1.34, 1.52, "Cu")):
        a.circle((px, py), 0.155, fill=METAL, color="ink", width=0.8)
        a.label((px, py), rf"\mathrm{{{w}}}", pos="center")
    a.arrow((0.92, 1.42), (0.92, 1.0), color="muted", width=1.1)
    a.caption = "an empty place"

    inch(b)
    b.path([(0.0, -0.02), (0.0, 1.66)], color="ink", width=0.8)
    for k, (name, v, word) in enumerate(BARS):
        h = 1.50 - 0.27 * k
        if v:
            b.path([(0, h - 0.085), (0.0175 * v, h - 0.085), (0.0175 * v, h + 0.085), (0, h + 0.085)], closed=True, color="ink",
                   width=0.7, fill=METAL)
        b.text((-0.04, h), name, pos="left", size="small", gap=1)
        b.text((0.0175 * v + 0.02, h), word, pos="right", size="small", gap=2)
    b.text((0.85, -0.10), "activity (percent of zinc)", pos="below", size="small", gap=0)
    b.caption = "six metals"
