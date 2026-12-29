"""M2, Chapter 9, fig:m2-09-side-by-side. Glycolysis down, gluconeogenesis up. One coin is one ATP or GTP for a glucose.

Steps near and far from equilibrium: Chandel 2021 (glycolysis); Abekawa and others 2026 (liver of mice)."""

from _m2_09 import BACK, ENZ, SUGAR, inch, lines, money, tint
from bhb.figlib import figure

X = 2.45
CARDS = [("glucose", 3.02, 0.36), ("glucose 6-phosphate", 2.52, 0.67), ("fructose 6-phosphate", 2.08, 0.68),
         ("fructose 1,6-bisphosphate", 1.56, 0.82), ("phosphoenolpyruvate", 0.86, 0.70), ("pyruvate", 0.0, 0.36)]
DOWN = {"color": SUGAR, "width": 1.5, "arrow": "->"}
UP = {"color": SUGAR, "width": 1.5, "arrow": "->", "dash": "dashed"}


@figure("m2-09-side-by-side", size=(5.29, 3.58),
        alt="A column from glucose at the top to pyruvate at the bottom. Left, arrows go down for glycolysis. Right,"
            " dashed arrows go up for gluconeogenesis. Double arrows join glucose 6-phosphate with fructose 6-phosphate"
            " and fructose 1,6-bisphosphate with phosphoenolpyruvate. Three loops on each side are the steps that"
            " differ. One goes through oxaloacetate in the matrix, one ends in the endoplasmic reticulum.")
def draw(c):
    inch(c)
    at = {}
    for name, y, w in CARDS:
        at[name] = (y, w)
        c.rounded_rect(X - w, y - 0.105, X + w, y + 0.105, 0.05, fill=tint(SUGAR, 0.88), color=SUGAR, width=0.8)
        c.text((X, y), name)
    g, g6, f6, f16, pep, pyr = (at[n[0]] for n in CARDS)

    # rooms
    c.rounded_rect(3.20, 2.37, 5.22, 3.19, 0.1, fill=tint("membrane", 0.88), color="membrane", width=0.7, layer=BACK)
    c.rounded_rect(3.20, -0.17, 5.22, 0.66, 0.1, fill=tint("energy", 0.92), color="energy", width=0.7, layer=BACK)
    c.text((3.64, 3.03), "endoplasmic reticulum", pos="right", color="membrane", gap=0)
    c.text((5.14, 0.50), "matrix", pos="left", color="energy", gap=0)

    # down on the left: three loops, with the coins
    def left(a, b, x, name, n, sign):
        c.path([(X - a[1], a[0]), (x, a[0]), (x, b[0]), (X - b[1], b[0])], **DOWN)
        m = (a[0] + b[0]) / 2
        c.text((x - 0.07, m + 0.09), name, pos="left", color=ENZ, gap=0)
        money(c, (x - 0.12 - 0.15 - 0.16 * (n - 1) - 0.02, m - 0.09), n, sign)

    left(g, g6, 1.42, "hexokinase", 1, "-")
    left(f6, f16, 1.42, "phosphofructokinase", 1, "-")
    left(pep, pyr, 1.42, "pyruvate kinase", 2, "+")

    # the shared steps
    c.path([(X, g6[0] - 0.12), (X, f6[0] + 0.12)], color=SUGAR, width=1.5, arrow="<->")
    c.path([(X, f16[0] - 0.12), (X, pep[0] + 0.12)], color=SUGAR, width=1.5, arrow="<->")
    m = (f16[0] + pep[0]) / 2
    money(c, (X - 0.62, m), 2, "+")
    money(c, (X + 0.20, m), 2, "-")

    # up on the right: three detours
    c.path([(X + g6[1], g6[0]), (3.52, g6[0]), (3.52, g[0] - 0.02), (X + g[1], g[0] - 0.02)], **UP)
    c.text((3.60, 2.72), "glucose 6-phosphatase", pos="right", color=ENZ, gap=0)
    c.path([(X + f16[1], f16[0]), (3.52, f16[0]), (3.52, f6[0]), (X + f6[1], f6[0])], **UP)
    lines(c, (3.60, (f16[0] + f6[0]) / 2), "fructose|1,6-bisphosphatase", pos="right", align="left", color=ENZ, gap=0)
    c.path([(X + pyr[1], 0.0), (3.52, 0.0), (3.52, 0.33)], **UP)
    c.rounded_rect(3.27, 0.34, 4.23, 0.55, 0.05, fill=tint(SUGAR, 0.88), color=SUGAR, width=0.8)
    c.text((3.75, 0.445), "oxaloacetate")
    c.text((3.60, 0.16), "pyruvate carboxylase", pos="right", color=ENZ, gap=0)
    money(c, (3.67, -0.05), 2, "-")
    c.path([(3.52, 0.56), (3.52, pep[0]), (X + pep[1], pep[0])], **UP)
    lines(c, (3.60, 0.97), "phosphoenolpyruvate|carboxykinase", pos="right", align="left", color=ENZ, gap=0)
    money(c, (4.55, 0.89), 2, "-")

    # the names of the two paths
    c.path([(0.12, 1.42), (0.12, 1.14)], **DOWN)
    c.text((0.22, 1.28), "glycolysis", pos="right", gap=0)
    c.path([(0.12, 0.76), (0.12, 1.04)], **UP)
    c.text((0.22, 0.90), "gluconeogenesis", pos="right", gap=0)
