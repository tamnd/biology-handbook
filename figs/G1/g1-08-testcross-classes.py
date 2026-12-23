"""G1, Chapter 8, fig:testcross-classes. The four classes of the worked test cross: two tall parental bars and two
short recombinant bars. The recombinants, 180 of 1000, give a recombination frequency of 18 per cent.
"""

from _g1_08 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


YS = 0.007          # vertical units per offspring
Y0 = 0.4            # baseline


def py(n):
    return Y0 + n * YS


CLASSES = [
    (1.6, 415, "grey\nnormal", "light"),
    (3.1, 405, "black\nvestigial", "light"),
    (5.3, 92, "grey\nvestigial", tint("accent", 0.5)),
    (6.8, 88, "black\nnormal", tint("accent", 0.5)),
]


@figure("g1-08-testcross-classes", size=(w(0.9), 3.2), aspect="auto",
        alt="A bar chart with four vertical bars for the four classes of a test cross. From left to right: grey"
            " normal at height 415 and black vestigial at height 405 are tall and labelled parental; grey vestigial"
            " at height 92 and black normal at height 88 are short and labelled recombinant. The vertical axis is the"
            " number of offspring from 0 to 500. A bracket over the two short bars is labelled recombinants, 180 of"
            " 1000, recombination frequency 18 per cent. A note reads: a worked illustration, not a real count.")
def testcross_classes(c):
    # y axis
    c.segment((0.8, Y0), (0.8, py(500) + 0.2), color="ink", width=1.0, arrow="->")
    for n in (0, 100, 200, 300, 400, 500):
        c.tick((0.8, py(n)), (1, 0))
        c.text((0.66, py(n)), str(n), pos="left", size="footnotesize", color="mutedtext")
    c.text((0.8, py(500) + 0.2), "offspring", pos="above", size="footnotesize", color="mutedtext")
    c.segment((0.8, Y0), (7.8, Y0), color="ink", width=1.0)

    for x, n, label, fill in CLASSES:
        c.rounded_rect(x - 0.42, Y0, x + 0.42, py(n), 0.0, color="ink", width=1.0, fill=fill)
        for k, line in enumerate(label.split("\n")):
            c.text((x, Y0 - 0.18 - 0.3 * k), line, pos="below", size="footnotesize")
        c.text((x, py(n) + 0.12), str(n), pos="above", size="footnotesize", color="mutedtext")

    c.text((2.35, py(455)), "parental", pos="center", size="footnotesize")
    c.brace((7.3, py(130)), (4.8, py(130)), color="accent")
    c.text((6.05, py(210)), "recombinants", pos="center", size="footnotesize", color="accent")
    c.text((6.05, py(170)), "180 of 1000, RF 18 per cent", pos="center", size="footnotesize", color="accent")
    c.text((4.2, py(500) + 0.2), "a worked illustration, not a real count", pos="right",
           size="footnotesize", color="mutedtext")
