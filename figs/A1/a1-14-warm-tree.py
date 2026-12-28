"""A1, Chapter 14, fig:a1-14-warm-tree (06-heat-made-inside.md). New traits on the tree of the amniotes; heat arose on two lines."""

from _a1_03 import animal
from _a1_14 import CODE, bar, flat, hot, line, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55
TOP = 2.62
XS = {"lizard": 0.72, "crocodile": 1.62, "hen": 2.55, "platypus": 3.7, "cat": 4.75}


@figure("a1-14-warm-tree", size=(W, H), aspect="equal",
        alt="A tree with five tips, time from bottom to top: lizard, crocodile, hen, platypus and cat. Crocodile and hen meet, then the lizard joins them. Platypus and cat meet, and all five"
            " meet at the base. Bars: egg with an amnion at the base, feathers on the line of the hen, hair and milk on the line shared by platypus and cat, young born alive on the line of the"
            " cat. Two marks in the accent colour read heat made inside, one on the line to the hen and one on the line to the mammals.")
def warm_tree(c):
    c.view(0, W, 0, H)
    flat(c, "lizard", XS["lizard"], TOP + 0.26, 0.72)
    flat(c, "crocodile", XS["crocodile"], TOP + 0.26, 0.8)
    for n, s, up in (("hen", 0.52, 0.0), ("platypus", 0.78, 0.02), ("cat", 0.58, 0.0)):
        animal(c, n, XS[n], TOP + 0.25 + up, s)
    for n, x in XS.items():
        say(c, x, TOP + 0.12, n)
    yb, yl, ym, y0 = 1.5, 1.02, 1.5, 0.56
    xb = (XS["crocodile"] + XS["hen"]) / 2
    xl = (XS["lizard"] + xb) / 2
    xm = (XS["platypus"] + XS["cat"]) / 2
    x0 = (xl + xm) / 2
    line(c, (XS["crocodile"], TOP), (XS["crocodile"], yb), (XS["hen"], yb), (XS["hen"], TOP))
    line(c, (XS["lizard"], TOP), (XS["lizard"], yl), (xb, yl), (xb, yb))
    line(c, (XS["platypus"], TOP), (XS["platypus"], ym), (XS["cat"], ym), (XS["cat"], TOP))
    line(c, (xl, yl), (xl, y0), (xm, y0), (xm, ym))
    line(c, (x0, y0), (x0, 0.08))
    bar(c, x0, 0.3, color="ink")
    say(c, x0 + 0.17, 0.3, "egg with an amnion", pos="right")
    bar(c, XS["hen"], 2.32, color="ink")
    say(c, XS["hen"] + 0.16, 2.32, "feathers", pos="right")
    hot(c, XS["hen"], 1.94)
    say(c, XS["hen"] + 0.14, 1.98, ["heat made", "inside"], pos="right")
    bar(c, XS["cat"], 2.16, color="ink")
    say(c, XS["cat"] - 0.16, 2.24, ["young born", "alive"], pos="left")
    bar(c, xm, 0.82, color="ink")
    say(c, xm - 0.16, 0.82, "hair and milk", pos="left")
    hot(c, xm, 1.16)
    say(c, xm - 0.14, 1.2, "heat made inside", pos="left")
    c.arrow((0.12, 0.3), (0.12, TOP), color="muted", width=1.1)
    say(c, 0.02, 0.19, "time", pos="right", color="mutedtext")
