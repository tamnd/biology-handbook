"""F2, Chapter 8, fig:opening-plate. Where the mass of a tree comes from: carbon dioxide from the air and water from
the soil build the wood, whose dry mass is about half carbon."""

from _f2_08 import CODE, pot, tree, w, WOOD
from _f2_kit import lines
from bhb.figlib import figure, tint


@figure("f2-08-opening-plate", size=(w(1), 3.2),
        alt="A large oak tree on a patch of ground. Thick arrows point into the leafy crown from the air, each"
            " labelled carbon dioxide. A thin arrow points up from the roots, labelled water. A short, faint arrow"
            " from the soil is labelled minerals, only a trace. A bracket over the trunk and crown is labelled the dry"
            " mass of the wood is about half carbon. A small panel at the bottom left shows a potted willow on a"
            " balance, with the tree much heavier than the little soil it grew in.")
def opening_plate(c):
    x = 2.65
    # the oak, with its roots under the ground
    for end, bow in ((-0.62, -0.2), (-0.3, -0.05), (0.02, 0.0), (0.34, 0.05), (0.66, 0.2)):
        c.spline([(x + bow * 0.4, 0.02), (x + bow, -0.12), (x + end, -0.3)], color=WOOD, width=2.2)
    c.segment((1.45, 0), (3.95, 0), width=1.3)
    tree(c, x, 0, 2.7)
    # carbon dioxide into the crown
    for y0, y1, end in ((2.45, 2.25, 1.98), (1.85, 1.75, 1.86), (1.2, 1.4, 1.96)):
        c.arrow((1.1, y0), (end, y1), width=1.6)
        c.text((1.06, y0), "$\\mathrm{CO_2}$", pos="left")
    c.text((0.95, 2.6), "from the air", pos="above")
    # water and a trace of minerals from the soil
    c.arrow((2.15, -0.2), (2.42, 0.5), color="water", width=1.2)
    c.text((2.17, 0.17), "water", pos="left", color="water")
    c.arrow((3.3, 0.42), (2.88, 0.12), color="muted", width=0.8, dash="dashed")
    lines(c, (3.34, 0.42), r"minerals,\\a trace", pos="right", align="left", color="mutedtext")
    c.brace((4.05, 2.62), (4.05, 0.0))
    lines(c, (4.16, 1.31), r"dry mass:\\about half\\carbon", pos="right", align="left")
    # the willow in its pot
    c.rounded_rect(-0.3, -0.32, 0.95, 0.98, 0.06, color="muted", width=0.8, fill=tint("ink", 0.96))
    tree(c, 0.32, 0.18, 0.55)
    pot(c, 0.32, -0.08, 0.42, 0.28)
    c.text((0.32, 0.93), "tree: heavier", pos="below", gap=0)
    c.text((0.32, -0.3), "soil: the same", pos="above", gap=0)
