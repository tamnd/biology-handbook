"""A1, Chapter 3, fig:a1-03-platypus (03-early-branch-and-old-trait.md). Old and new traits on the tree of hen, platypus, cat
and human. The bars stand on the line where a trait is first seen among these animals."""

from _a1_03 import animal, line, say, time_arrow, w
from bhb.figlib import figure

W, H = w(1), 3.3
TOP = 2.42
XS = {"hen": 1.15, "platypus": 2.35, "cat": 3.55, "human": 4.55}


def bar(c, x, y, old=False, half=0.12):
    c.polygon([(x - half, y - 0.038), (x + half, y - 0.038), (x + half, y + 0.038), (x - half, y + 0.038)],
              fill="white" if old else "accent", color="ink" if old else "accent", width=1.3)


@figure("a1-03-platypus", size=(W, H), aspect="equal",
        alt="A tree with four tips: hen, platypus, cat and human, with time from bottom to top. The hen joins at the oldest "
            "node. The platypus joins next, and cat and human meet last. An open bar on the lowest line marks an old trait, "
            "lays eggs. Filled bars mark new traits: hair and milk on the line of the three mammals; electric sense and "
            "venom spur on the line of the platypus; young born without a shell on the line shared by cat and human.")
def platypus(c):
    c.view(0, W, 0, H)
    for n, s, up in (("hen", 0.52, 0.0), ("platypus", 0.80, 0.03), ("cat", 0.58, 0.0), ("human", 0.62, 0.0)):
        animal(c, n, XS[n], TOP + 0.25, s)
        say(c, XS[n], TOP + 0.12, n)
    yc, ym, yr = 1.86, 1.20, 0.56
    xc = (XS["cat"] + XS["human"]) / 2
    xm = (XS["platypus"] + xc) / 2
    xr = (XS["hen"] + xm) / 2
    for y, kids in ((yc, ((XS["cat"], TOP), (XS["human"], TOP))), (ym, ((XS["platypus"], TOP), (xc, yc))), (yr, ((XS["hen"], TOP), (xm, ym)))):
        (xa, ya), (xb, yb) = kids
        line(c, (xa, ya), (xa, y), (xb, y), (xb, yb), width=1.6)
    line(c, (xr, yr), (xr, 0.10), width=1.6)
    bar(c, xr, 0.32, old=True)
    say(c, xr - 0.20, 0.32, "lays eggs", pos="left")
    bar(c, xm, 0.90)
    say(c, xm + 0.20, 0.90, "hair and milk", pos="right")
    bar(c, XS["platypus"], 2.04)
    say(c, XS["platypus"] - 0.18, 2.04, "electric sense", pos="left")
    bar(c, XS["platypus"], 1.62)
    say(c, XS["platypus"] - 0.18, 1.62, "venom spur", pos="left")
    bar(c, xc, 1.52)
    say(c, xc + 0.18, 1.60, ["young born", "without a shell"], pos="right")
    bar(c, 3.90, 0.42, old=True)
    say(c, 4.10, 0.42, "old trait", pos="right")
    bar(c, 3.90, 0.18)
    say(c, 4.10, 0.18, "new trait", pos="right")
    time_arrow(c, (0.12, 0.30), (0.12, TOP), "time", "right", at=(0.17, 1.10))
