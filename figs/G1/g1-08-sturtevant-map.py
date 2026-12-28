"""G1, Chapter 8, fig:sturtevant-map. Sturtevant's map of 1913, redrawn from his data: five genes of the fruit fly
X chromosome laid on a line, each at its distance in map units from yellow at the left end.
"""

from _g1_08 import CODE, w  # noqa: F401
from bhb.figlib import figure


XS = 0.143
X0 = 0.9
YLINE = 3.0


def px(p):
    return X0 + p * XS


GENES = [
    (0.0, "yellow", "left"),
    (1.0, "white", "right"),
    (30.7, "vermilion", "left"),
    (33.7, "miniature", "right"),
    (57.6, "rudimentary", "left"),
]

STEPS = [
    (0.0, 1.0, "1.0"),
    (1.0, 30.7, "29.7"),
    (30.7, 33.7, "3.0"),
    (33.7, 57.6, "23.9"),
]


@figure("g1-08-sturtevant-map", size=(w(1), 3.0), aspect="equal",
        alt="A horizontal line standing for the X chromosome of the fruit fly, with five named points marked along it"
            " by short ticks. From the left end: yellow at 0.0, white at 1.0 very close to yellow, then a long empty"
            " stretch to vermilion at 30.7, miniature just beyond it at 33.7, then another long stretch to"
            " rudimentary at 57.6. Each point is labelled with the gene name above and its map position below. Small"
            " brackets under the line give the step distances: yellow to white 1.0, white to vermilion 29.7,"
            " vermilion to miniature 3.0, miniature to rudimentary 23.9. A heading reads Sturtevant's map, 1913,"
            " distances in map units.")
def sturtevant_map(c):
    c.text((px(28), 4.0), "Sturtevant's map, 1913, distances in map units", pos="center",
           size="footnotesize", color="mutedtext")

    # the chromosome line
    c.segment((px(0) - 0.2, YLINE), (px(57.6) + 0.2, YLINE), color="ink", width=1.4)

    for pos, name, side in GENES:
        x = px(pos)
        c.segment((x, YLINE - 0.14), (x, YLINE + 0.14), color="ink", width=1.1)
        c.point((x, YLINE), color="ink", r=1.8)
        # of two close genes the first has its words to the left of the tick, the second to the right
        dx = 0.06 if side == "right" else -0.06
        c.text((x - 1.6 * dx, YLINE + 0.34), name, pos=side, size="footnotesize")
        c.text((x - 1.6 * dx, YLINE - 0.32), f"{pos:.1f}", pos=side, size="footnotesize", color="mutedtext")

    # step braces under the line
    for a, b, label in STEPS:
        xa, xb = px(a), px(b)
        c.brace((xb, YLINE - 0.56), (xa, YLINE - 0.56), label=label, math=False, color="muted")
