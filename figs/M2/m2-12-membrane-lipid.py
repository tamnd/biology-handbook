"""M2, Chapter 12, fig:m2-12-membrane-lipid. One frame of three carbons, two chains, and then a choice."""

from _m2_12 import bilayer, chem, inch, lines
from bhb.figlib import figure, tint

Z, H = 0.062, 0.022  # one bond of a chain, across and half its height


def chain(c, x, y, kink=False, n=15, color="ink"):
    """A chain from (x, y) to the right; with a cis bond it turns down after the ninth carbon."""
    pts, a = [], (x, y)
    for k in range(n + 1):
        q = (a[0] + Z * k, a[1] + (H if k % 2 else -H))
        if kink and k > 8:
            d = k - 8
            q = (a[0] + Z * 8 + 0.05 * d, a[1] - H - 0.031 * d + (H if k % 2 else -H) * 0.8)
        pts.append(q)
    c.path(pts, color=color, width=1.1)
    if kink:
        c.path([(p[0] - 0.01, p[1] - 0.035) for p in pts[8:10]], color=color, width=1.1)


def frame(c, x, y, first="", second="", third="", hot=()):
    """Glycerol, its three carbons upright. A part is chain, kink, P or PC, else the OH group."""
    ys = (y + 0.2, y + 0.02, y - 0.3)
    c.segment((x, ys[0]), (x, ys[2]), width=2.0)
    for k, (yy, what) in enumerate(zip(ys, (first, second, third), strict=True)):
        col = "accent" if k in hot else "ink"
        c.segment((x, yy), (x + 0.1, yy), width=1.1, color=col)
        c.circle((x, yy), 0.036, n=16, fill="ink", color="ink", width=0.4)
        if what in ("chain", "kink"):
            chain(c, x + 0.1, yy, what == "kink", color=col)
        elif what:
            c.circle((x + 0.2, yy), 0.085, n=24, fill=tint("accent", 0.8) if k in hot else tint("ink", 0.85), color=col, width=0.9)
            c.label((x + 0.2, yy), r"\mathrm{P}", pos="center", color=col)
            if what == "PC":
                c.rounded_rect(x + 0.32, yy - 0.09, x + 0.9, yy + 0.09, 0.05, fill=tint("accent", 0.8), color=col, width=0.9)
                c.text((x + 0.61, yy), "choline", color=col)
        else:
            c.label((x + 0.12, yy), r"\mathrm{OH}", pos="right", color=col, gap=0.5)


@figure(
    "m2-12-membrane-lipid",
    size=(5.3, 3.3),
    alt=(
        "A path that forks. Top left: glycerol 3-phosphate, three carbon atoms with a phosphate on the third. Two chains come on"
        " and give phosphatidic acid; the second chain has one bend. The phosphate leaves and gives diacylglycerol. From there"
        " one arrow leads to fat, with a third chain, and one to phosphatidylcholine, with phosphate and choline, beside a piece"
        " of a membrane."
    ))
def lipid(c):
    inch(c)
    frame(c, 0.1, 2.75, third="P")
    c.text((0.42, 2.2), "glycerol 3-phosphate")
    c.arrow((0.72, 2.75), (1.7, 2.75), width=1.1)
    lines(c, (1.21, 2.92), "two chains", color="accent")
    frame(c, 1.95, 2.75, "chain", "kink", "P", hot=(0, 1))
    c.text((2.45, 2.2), "phosphatidic acid")
    c.arrow((3.12, 2.75), (3.72, 2.75), width=1.1)
    chem(c, (3.42, 2.92), "P_{i}", color="muted")
    frame(c, 3.95, 2.75, "chain", "kink")
    c.text((4.45, 2.2), "diacylglycerol")
    c.path([(4.55, 2.08), (4.55, 1.62)], arrow="->", width=1.1)
    lines(c, (4.45, 1.88), "a third chain", pos="left", align="right", color="accent")
    c.path([(3.9, 2.08), (2.35, 1.62)], arrow="->", width=1.1)
    lines(c, (2.75, 1.92), "phosphate and choline", pos="left", align="right", color="accent")
    frame(c, 3.95, 1.25, "chain", "kink", "chain", hot=(2,))
    c.text((4.45, 0.7), "fat, for the store")
    frame(c, 1.75, 1.25, "chain", "kink", "PC", hot=(2,))
    c.text((2.15, 0.7), "phosphatidylcholine")
    bilayer(c, 0.12, 4.9, 0.22, high=0.36, step=0.114)
    c.arrow((2.15, 0.6), (2.15, 0.48), width=1.1)
