"""B1, Chapter 15, fig:b1-15-disc-plate (section 3). A drawn disc test with made-up numbers, and the curve of the worked example."""

from _b1_15 import LAWN, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.0
MM = 2.44 / 90          # inches for a millimetre: a dish of 90 mm
DISCS = [("A", -17, 17, 24), ("B", 18, 17, 17), ("C", -17, -18, 6), ("D", 18, -18, 12)]


@figure("b1-15-disc-plate", size=(W, H), panels=2, cols=2, aspect="equal",
        alt="Two panels. Panel a: a round plate with an even grey lawn and four white paper discs marked A, B, C and D. Round A is a clear ring 24 millimetres wide, round B "
            "one of 17 millimetres, round D one of 12 millimetres. C has no ring. A scale bar shows 20 millimetres. Panel b: concentration against the distance from the rim "
            "of a disc, from 0 to 15 millimetres. A falling curve starts at 64 units and halves every 3 millimetres. A dashed line at 8 units meets the curve at 9 "
            "millimetres, and another at 32 units meets it at 3 millimetres.")
def disc_plate(a, b):
    a.view(0, 2.55, 0, 2.60)
    x, y = 1.27, 1.37
    a.circle((x, y), 45 * MM, fill="white", color="ink", width=1.4)
    a.circle((x, y), 43 * MM, fill=LAWN, color="muted", width=0.6)
    for name, dx, dy, ring in DISCS:
        p = (x + dx * MM, y + dy * MM)
        if ring > 6:
            a.circle(p, ring / 2 * MM, fill="white", color=None)
        a.circle(p, 3 * MM, fill="white", color="ink", width=0.9)
        a.text((p[0], p[1] - ring / 2 * MM - 0.10), name)
    a.path([(0.05, 0.03), (0.05 + 20 * MM, 0.03)], color="ink", width=2.0)
    say(a, 0.05 + 20 * MM + 0.05, 0.05, "20~mm", pos="right")
    b.view(0, 2.55, 0, 2.60)
    f = ph.Frame(b, (0, 15), (0, 64), box=(0.36, 0.50, 2.38, 2.22))
    f.axes(x="", y="", xticks=range(0, 16, 3), yticks=[0, 8, 16, 32, 48, 64], over=0.08)
    f.curve(lambda d: 64 * 0.5 ** (d / 3), color="ink", width=1.8)
    say(b, 0.02, 2.46, "concentration, units", pos="right")
    say(b, 2.46, 0.13, "mm from the rim", pos="left")
    for level, d in ((32, 3), (8, 9)):
        b.path([f(0, level), f(d, level), f(d, 0)], color="accent", width=1.4, dash="dashed")
        b.circle(f(d, level), 0.038, fill="accent", color="white", width=0.6)
    say(b, *(f(3, 32) + (0.10, 0.10)), "needs 32 units", pos="right")
    say(b, *(f(9, 8) + (0.09, 0.105)), "needs 8 units", pos="right")
    a.caption = "a plate"
    b.caption = "where the ring ends"
