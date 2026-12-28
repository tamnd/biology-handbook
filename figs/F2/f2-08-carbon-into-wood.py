"""F2, Chapter 8, fig:carbon-into-wood. The leaf takes in carbon dioxide and water and builds glucose; the dry mass of
wood is about half carbon from the air, most of the rest oxygen, and a little hydrogen from water."""

import numpy as np

from _f2_08 import CODE, w, wood_bar
from _f2_kit import lines
from bhb.figlib import figure, tint


@figure("f2-08-carbon-into-wood", size=(w(0.9), 2.7),
        alt="On the left, a leaf with an arrow of carbon dioxide coming in from the air and an arrow of water coming"
            " up from the roots, and an arrow of oxygen going out. An equation strip shows six carbon dioxide plus"
            " six water give glucose plus six oxygen. On the right, a tall bar for the dry mass of wood, split into"
            " about one half carbon, a little under one half oxygen, and a thin band of hydrogen. The carbon band is"
            " labelled from the air, the hydrogen band from water.")
def carbon_into_wood(c):
    # the leaf on its stalk, and the three arrows
    a = np.radians(25)
    turn = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    at = lambda x, y: np.array([1.3, 1.65]) + turn @ np.array([x, y])
    c.spline([(0.55, 0.62), (0.6, 0.95), at(-0.62, 0)], color="plastid", width=2.0)
    edge = [(-0.66, 0), (-0.35, 0.27), (0.1, 0.32), (0.5, 0.14), (0.75, 0), (0.5, -0.14), (0.1, -0.32), (-0.35, -0.27)]
    c.spline([at(*p) for p in edge], closed=True, fill=tint("plastid", 0.5), width=1.1)
    c.segment(at(-0.64, 0), at(0.6, 0), width=0.7)
    for x in (-0.3, 0.0, 0.3):
        for s in (1, -1):
            c.segment(at(x, 0), at(x + 0.11, s * 0.13), color="muted", width=0.5)
    c.arrow((0.1, 1.95), (0.75, 1.75), width=1.1)
    c.text((0.05, 2.0), "$\\mathrm{CO_2}$", pos="above")
    c.arrow((0.35, 0.6), (0.4, 1.05), color="water", width=1.1)
    c.text((0.28, 0.8), "water", pos="left", color="water")
    c.arrow(at(0.68, 0.18), at(1.15, 0.35), color="plastid", width=1.1)
    c.text(at(1.17, 0.36), "$\\mathrm{O_2}$", pos="right", color="plastid")
    c.rounded_rect(-0.2, 0, 2.6, 0.36, 0.05, width=0.9, fill=tint("water", 0.75))
    c.text((1.2, 0.18), "$6\\,\\mathrm{CO_2} + 6\\,\\mathrm{H_2O} \\rightarrow \\mathrm{C_6H_{12}O_6} + 6\\,\\mathrm{O_2}$")
    # the bar of dry wood, by element
    mid = wood_bar(c, 3.05, 0, 0.5, 2.2)
    for y, name in zip(mid, (r"carbon,\\from the air", "oxygen", r"hydrogen,\\from water")):
        lines(c, (3.62, y), name, pos="right", align="left")
    c.text((3.3, 2.25), "dry wood", pos="above")
