"""M1, Chapter 15, fig:m1-15-trypsin-cascade. Enteropeptidase makes the first trypsin, and trypsin does the other cuts."""

from _m1_15 import ENZ, PRO, inch, lines
from bhb.figlib import BACK, MAIN, figure, tint

H = 0.13


def box(c, x, y, w, word, color, k):
    c.rounded_rect(x, y - H, x + w, y + H, 0.07, fill=tint(color, k), color=color, width=0.9, layer=MAIN)
    c.text((x + w / 2, y), word, box=(w * 2.54, 0.4))


@figure("m1-15-trypsin-cascade", size=(5.35, 2.6),
        alt="A flow drawing. At the left an orange box, enteropeptidase, on the wall of the gut. An arrow from it leads"
            " to the change of trypsinogen into trypsin. From trypsin three arrows lead to three changes one below the"
            " other: chymotrypsinogen to chymotrypsin, proelastase to elastase, procarboxypeptidase to"
            " carboxypeptidase. A thin dashed arrow bends from trypsin back to trypsinogen.")
def draw(c):
    inch(c)
    c.rounded_rect(0.0, 0.05, 0.14, 2.5, 0.05, fill=tint("series2", 0.80), color="series2", width=0.8, layer=BACK)
    lines(c, (0.22, 0.60), "wall of|the gut", pos="right", align="left", gap=0)
    # the first change stands upright: trypsinogen above, trypsin below
    x, high, low = 1.98, 2.36, 1.52
    box(c, 0.07, 1.96, 1.24, "enteropeptidase", PRO, 0.65)
    box(c, x - 0.52, high, 1.04, "trypsinogen", ENZ, 0.90)
    box(c, x - 0.52, low, 1.04, "trypsin", ENZ, 0.62)
    c.arrow((x, high - H - 0.03), (x, low + H + 0.03), color="ink", width=1.2)
    c.arrow((1.35, 1.96), (x - 0.05, 1.96), color=PRO, width=1.2)
    c.spline([(x + 0.55, low), (x + 0.80, 1.70), (x + 0.85, 1.96), (x + 0.80, 2.20), (x + 0.56, high)], color=ENZ,
             width=0.8, dash="dashed", arrow="->")
    for i, (word, k) in enumerate((("zymogen", 0.90), ("active enzyme", 0.62))):
        y = 2.30 - 0.34 * i
        c.rounded_rect(3.62, y - 0.08, 3.86, y + 0.08, 0.04, fill=tint(ENZ, k), color=ENZ, width=0.9)
        c.text((3.92, y), word, pos="right", gap=0)
    # the other three lie flat, and trypsin reaches each of their arrows from above
    trunk, rows = 1.62, (0.98, 0.54, 0.10)
    c.path([(trunk, low - H), (trunk, rows[-1] + 0.215)], color=ENZ, width=1.2)
    for y, old, new in zip(rows, ("chymotrypsinogen", "proelastase", "procarboxypeptidase"),
                           ("chymotrypsin", "elastase", "carboxypeptidase"), strict=True):
        box(c, 1.80, y, 1.62, old, ENZ, 0.90)
        box(c, 3.96, y, 1.36, new, ENZ, 0.62)
        c.arrow((3.45, y), (3.93, y), color="ink", width=1.2)
        c.path([(trunk, y + 0.215), (3.66, y + 0.215), (3.66, y + 0.03)], color=ENZ, width=1.2, arrow="->")
