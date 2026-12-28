"""F1, Chapter 14, fig:summary. The chapter in one picture: one measure, carbon, carried from the whole living
world through the three great blocks and the contest of people against the wild to the lesson of the chapter.
"""

from _f1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


BOXES = [(0.62, "the unit", ("carbon,", "550 Gt C in", "all of life")), (1.97, "the blocks", ("plants, microbes,", "a sliver of", "animals")),
         (3.32, "the contest", ("people outweigh", "wild mammals", "ten to one")),
         (4.67, "the lesson", ("the weight of life", "is not where", "the eye looks"))]


@figure("f1-14-summary", size=(w(1), 1.95), aspect="equal",
        alt="Four panels in a row joined by arrows, each a step from the chapter. The first, the unit, shows a"
            " lump of carbon and reads weigh life in carbon, 550 gigatonnes in all. The second, the blocks,"
            " shows a large plant block, a smaller microbe block and a tiny animal sliver and reads plants four"
            " fifths, microbes most of the rest, animals a sliver. The third, the contest, shows three bars and"
            " reads people outweigh wild mammals ten to one, livestock more. The fourth, the lesson, shows an"
            " eye and reads the weight of life is not where the eye looks. The picture carries one measure,"
            " carbon, from the whole living world down to the contest of people against the wild.")
def summary(c):
    # the unit of the canvas is one inch
    for x, title, lines in BOXES:
        c.rounded_rect(x - 0.58, 0.05, x + 0.58, 1.9, 0.08, color="ink", width=1.0, fill="white")
        c.text((x, 1.76), "\\strut " + title, pos="center", size="footnotesize")
        for k, line in enumerate(lines):
            c.text((x, 0.58 - 0.18 * k), "\\strut " + line, pos="center", size="footnotesize", color="mutedtext")
        if x < 4:
            c.segment((x + 0.59, 0.98), (x + 0.76, 0.98), color="ink", width=1.0, arrow="->")
    # a lump of carbon
    lump = [(-0.26, -0.12), (-0.2, 0.12), (-0.02, 0.22), (0.2, 0.14), (0.27, -0.06), (0.1, -0.2), (-0.12, -0.19)]
    c.polygon([(0.62 + a, 1.24 + b) for a, b in lump], color="ink", width=1.0, fill=tint("ink", 0.25))
    c.path([(0.62 + a, 1.24 + b) for a, b in ((-0.2, 0.12), (-0.04, 0.0), (0.2, 0.14))], color="light", width=0.7)
    c.segment((0.58, 1.24), (0.72, 1.04), color="light", width=0.7)
    # the three blocks, areas true to 450, 93 and 2 gigatonnes
    x0, y0, side = 1.6, 0.86, 0.74
    px, h = x0 + side * 450 / 545, side * 2 / 95
    for xa, ya, xb, yb, k in ((x0, y0, px, y0 + side, 0.78), (px, y0, x0 + side, y0 + side, 0.92),
                              (px, y0, x0 + side, y0 + h, 0.0)):
        c.polygon([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], color="ink", width=0.8, fill=tint("ink", k))
    # livestock, people and wild mammals, from the top
    for i, (v, k) in enumerate(((0.1, 0.78), (0.06, 0.5), (0.007, 0.15))):
        y = 1.46 - 0.24 * i
        c.polygon([(2.9, y - 0.07), (2.9 + 8.4 * v, y - 0.07), (2.9 + 8.4 * v, y + 0.07), (2.9, y + 0.07)], color="ink",
                  width=0.8, fill=tint("ink", k))
    # an eye that looks away from the weight
    c.spline([(4.37, 1.22), (4.52, 1.34), (4.67, 1.38), (4.82, 1.34), (4.97, 1.22), (4.82, 1.1), (4.67, 1.06), (4.52, 1.1)],
             closed=True, color="ink", width=1.0, fill="white")
    c.circle((4.75, 1.22), 0.1, color="ink", width=0.8, fill="ink")
