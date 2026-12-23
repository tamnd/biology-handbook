"""F2, Chapter 8, fig:carbon-into-wood. The leaf takes in carbon dioxide and water and builds glucose; the dry mass of
wood is about half carbon from the air, most of the rest oxygen, and a little hydrogen from water."""

import numpy as np

from _f2_08 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def leaf(c, at, scale=1.0, angle=25.0):
    a = np.radians(angle)
    rot = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    base = [(-1.0, 0.0), (-0.35, 0.5), (0.35, 0.5), (1.0, 0.0), (0.35, -0.5), (-0.35, -0.5)]
    pts = [np.asarray(at) + scale * (rot @ np.array(p)) for p in base]
    c.spline(pts, color="ink", width=1.1, closed=True, fill=tint("plastid", 0.45))
    rib = [np.asarray(at) + scale * (rot @ np.array(p)) for p in [(-0.95, 0.0), (0.95, 0.0)]]
    c.segment(rib[0], rib[1], color="ink", width=0.6)


@figure("f2-08-carbon-into-wood", size=(w(0.9), 3.1),
        alt="On the left, a leaf with an arrow of carbon dioxide coming in from the air and an arrow of water coming"
            " up from the roots, and an arrow of oxygen going out. An equation strip shows six carbon dioxide plus"
            " six water give glucose plus six oxygen. On the right, a tall bar for the dry mass of wood, split into"
            " about one half carbon, a little under one half oxygen, and a thin band of hydrogen. The carbon band is"
            " labelled from the air, the hydrogen band from water.")
def carbon_into_wood(c):
    # the leaf and its arrows
    lx, ly = 2.3, 4.2
    leaf(c, (lx, ly), scale=1.15)
    c.arrow((0.1, ly + 0.2), (lx - 1.2, ly + 0.2), color="muted", width=1.0)
    c.label((0.1, ly + 0.5), r"\mathrm{CO_2}", pos="right", color="muted", size="footnotesize")
    c.arrow((lx - 0.2, 2.4), (lx - 0.4, ly - 1.0), color="water", width=1.0)
    c.text((lx - 0.9, 2.9), "water", pos="left", color="water", size="footnotesize")
    c.arrow((lx + 1.1, ly + 0.4), (lx + 2.1, ly + 1.1), color="plastid", width=1.0)
    c.label((lx + 2.1, ly + 1.1), r"\mathrm{O_2}", pos="right", color="plastid", size="footnotesize")
    # the equation strip
    c.rounded_rect(-0.2, 0.3, 5.9, 1.2, 0.12, color="ink", width=0.9, fill=tint("water", 0.25))
    c.label((2.85, 0.75),
            r"6\,\mathrm{CO_2} + 6\,\mathrm{H_2O} \rightarrow \mathrm{C_6H_{12}O_6} + 6\,\mathrm{O_2}",
            pos="center", size="footnotesize")

    # the bar of dry wood, by element
    bx, by, bw, H = 7.6, 0.3, 1.2, 4.6
    parts = [("carbon", 0.50, tint("ink", 0.5), "from the air"),
             ("oxygen", 0.44, tint("energy", 0.4), ""),
             ("hydrogen", 0.06, tint("water", 0.45), "from water")]
    y = by
    for name, frac, col, note in parts:
        h = frac * H
        c.polygon([(bx, y), (bx + bw, y), (bx + bw, y + h), (bx, y + h)], fill=col, color="ink", width=0.9)
        c.text((bx + bw / 2, y + h / 2), name, pos="center", size="scriptsize")
        if note:
            c.text((bx + bw + 0.15, y + h / 2), note, pos="right", color="muted", size="scriptsize")
        y += h
    c.text((bx + bw / 2, y + 0.15), "dry wood", pos="above", size="footnotesize")
