"""F2, Chapter 8, fig:summary. The chapter in one picture: conservation of mass, the balanced equation and the mole
road, and carbon from the air building the wood."""

from _f2_08 import CODE, w, wood_bar
from _f2_kit import lines, panels
from bhb.figlib import figure, tint

ATOMS = [(0, 0.36, "C"), (-0.12, 0.1, "H"), (0.12, 0.1, "H"), (-0.12, -0.08, "H"), (0.12, -0.08, "H"),
         (-0.13, -0.3, "O"), (0.13, -0.3, "O"), (-0.13, -0.54, "O"), (0.13, -0.54, "O")]
KIND = {"C": (0.12, tint("ink", 0.5)), "O": (0.11, tint("energy", 0.32)), "H": (0.075, "white")}


def atoms(c):
    for side in (-0.45, 0.45):
        for x, y, el in ATOMS:
            r, col = KIND[el]
            c.circle((side + x, y), r, width=0.8, fill=col)
    c.arrow((-0.15, 0), (0.15, 0), width=1.1)


def road(c):
    at = [(-0.42, 0.25), (-0.42, -0.4), (0.42, -0.4), (0.42, 0.25)]
    for (x, y), word in zip(at, ("g", "mol", "mol", "g")):
        c.rounded_rect(x - 0.22, y - 0.14, x + 0.22, y + 0.14, 0.04, width=0.9, fill=tint("water", 0.7))
        c.text((x, y), word)
    c.arrow((-0.42, 0.08), (-0.42, -0.23), width=1.0)
    c.arrow((-0.17, -0.4), (0.17, -0.4), width=1.0)
    c.arrow((0.42, -0.23), (0.42, 0.08), width=1.0)


def wood(c):
    mid = wood_bar(c, -0.02, -0.6, 0.42, 1.12)
    for y, el in zip(mid, "COH"):
        c.text((0.44, y), el, pos="right")
    c.arrow((-0.58, mid[0]), (-0.07, mid[0]), width=1.1)
    c.text((-0.38, mid[0] + 0.03), "$\\mathrm{CO_2}$", pos="above")


@figure("f2-08-summary", size=(w(0.95), 2.6),
        alt="Three panels. The first, conservation of mass, shows a reaction arrow with the same atoms counted on"
            " both sides. The second, the balanced equation and the mole road, shows a mass turned into moles, crossed"
            " on a ratio, and turned back into a mass. The third, carbon into wood, shows carbon dioxide from the air"
            " building up a bar of wood that is about half carbon.")
def summary(c):
    panels(c, [(r"conservation\\of mass", atoms, "1 C, 4 H, 4 O"),
               (r"balanced equation,\\mole road", road, "$a\\,\\mathrm{A} + b\\,\\mathrm{B} \\to \\ldots$"),
               (r"carbon\\into wood", wood, "about half carbon")], pitch=1.67, high=2.2, middle=0.05)
