"""M2, Chapter 12, fig:m2-12-door. The same cell after a meal and after a night without food: one building block shuts a door."""

from _m2_12 import bilayer, inch, lines, row
from bhb.figlib import BACK, figure, tint

DX = 2.72


def way(c, p, q, hot=True, width=1.6, **kw):
    c.arrow(p, q, color="accent" if hot else "muted", width=width if hot else 0.9, **kw)


def room(c, x, title):
    c.text((x + 1.2, 2.98), title)
    c.rounded_rect(x, -0.02, x + 2.5, 0.92, 0.06, fill="#F6F3EE", color=None, layer=BACK)
    bilayer(c, x, x + 2.5, 1.02, high=0.17, step=0.104, gaps=((x + 1.5, x + 2.12),))


@figure(
    "m2-12-door",
    size=(5.3, 3.3),
    alt=(
        "Two halves with the same parts. Left, after a meal: thick arrows lead from sugar through acetyl-CoA and malonyl-CoA to"
        " a chain. A line with a flat end goes from malonyl-CoA to the carnitine door in the membrane of the mitochondrion, and the"
        " door is shut. Right, after a night without food: malonyl-CoA is grey and small, the door is open, and a thick arrow"
        " takes the chain through it to be broken down to acetyl-CoA."
    ))
def door(c):
    inch(c)
    room(c, 0, "after a meal")
    room(c, DX, "after a night without food")
    c.segment((2.61, 0.0), (2.61, 3.0), color="muted", width=0.6, dash="densely dashed")
    for x, fed in ((0, True), (DX, False)):
        tone = "ink" if fed else "muted"
        c.text((x + 0.55, 2.68), "sugar", color=tone)
        way(c, (x + 0.55, 2.57), (x + 0.55, 2.36), fed)
        c.text((x + 0.55, 2.25), "acetyl-CoA", color=tone)
        way(c, (x + 0.55, 2.14), (x + 0.55, 1.9), fed)
        c.text((x + 0.55, 1.77), "malonyl-CoA", color="accent" if fed else "muted")
        row(c, x + 1.42, 2.22, "00000000", step=0.115, r=0.045, zig=0.032)
        c.text((x + 1.82, 2.43), "chain")
        way(c, (x + 0.98, 1.88), (x + 1.36, 2.1), fed)
        gx = x + 1.81
        wall = {"fill": tint("protein", 0.7), "color": "protein", "width": 1.0}
        if fed:
            c.rounded_rect(gx - 0.26, 0.86, gx + 0.26, 1.18, 0.04, **wall)
            c.path([(x + 0.55, 1.66), (x + 0.55, 1.42), (gx, 1.42), (gx, 1.23)], color="accent", width=1.6)
            c.segment((gx - 0.16, 1.22), (gx + 0.16, 1.22), color="accent", width=2.4)
            c.arrow((gx, 2.1), (gx, 1.62), color="muted", width=0.9, dash="densely dashed")
            lines(c, (gx, 0.72), "door shut")
        else:
            for s in (-1, 1):
                c.rounded_rect(min(gx + s * 0.12, gx + s * 0.26), 0.86, max(gx + s * 0.12, gx + s * 0.26), 1.18, 0.03, **wall)
            way(c, (gx, 2.1), (gx, 0.62))
            c.text((gx - 0.32, 0.72), "door open", pos="left")
        if not fed:
            for k in range(4):
                row(c, gx - 0.78 + 0.36 * k, 0.45, "00", step=0.115, r=0.045, zig=0.032)
            c.text((gx - 0.18, 0.2), "acetyl-CoA, to be burned")
    c.text((0.06, 0.13), "matrix", pos="right", color="muted")
