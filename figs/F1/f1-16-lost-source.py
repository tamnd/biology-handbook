"""F1, Chapter 16, fig:lost-source. Two numbers that lost their provenance as they travelled: the ten to one claim,
which dropped its range until it stood as a hard fact and was corrected by the recount of 2016, and the amoeba
genome, which lost a checkable method and a traceable source and is set aside as unproven.
"""

from _f1_16 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


XS, HALF, UP = (0.62, 2.64, 4.66), 0.58, 0.34
ROWS = [
    (1.62, "the ten to one claim", (("1972 estimate:", "about $10^{14}$,", "a wide range"), ("textbook:", "ten to one,", "a hard fact"),
                                    ("corrected:", "about", "one to one")), (("range", "dropped"), ("recount", "2016"))),
    (0.39, "the amoeba genome", (("old measurement:", "rough method,", "no modern check"), ("a table:", "over 200 times", "human"),
                                 ("set aside", "as unproven")), (("source", "lost"), ("cannot", "be judged"))),
]


@figure("f1-16-lost-source", size=(w(1), 2.3), aspect="equal",
        alt="Two rows, each tracing a number from its source on the left to its later use on the right. The top"
            " row, the ten to one claim, starts at a 1972 estimate marked about ten to the fourteen with a wide"
            " range, then an arrow marked range dropped leads to a textbook box reading ten to one, a hard fact,"
            " and a final arrow marked recount 2016 leads to a corrected box reading about one to one. The"
            " bottom row, the amoeba genome, starts at an old measurement marked rough method, no modern check,"
            " then an arrow marked source lost leads to a table box reading over two hundred times human, and a"
            " final mark reads set aside as unproven.")
def lost_source(c):
    # the unit of the canvas is one inch
    for y, title, boxes, arrows in ROWS:
        c.text((XS[0] - HALF, y + UP + 0.15), "\\strut " + title, pos="right", size="footnotesize", gap=0)
        for i, (x, lines) in enumerate(zip(XS, boxes)):
            c.rounded_rect(x - HALF, y - UP, x + HALF, y + UP, 0.06, color="ink", width=1.0,
                           fill=tint("ink", 0.9) if i == 2 else "white")
            for k, line in enumerate(lines):
                c.text((x, y + 0.095 * (len(lines) - 1) - 0.19 * k), "\\strut " + line, pos="center", size="footnotesize")
        for a, b, words in zip(XS[:-1], XS[1:], arrows):
            c.segment((a + HALF + 0.05, y - 0.1), (b - HALF - 0.05, y - 0.1), color="ink", width=1.0, arrow="->")
            for k, line in enumerate(words):
                c.text(((a + b) / 2, y + 0.22 - 0.18 * k), "\\strut " + line, pos="center", size="footnotesize",
                       color="mutedtext")
