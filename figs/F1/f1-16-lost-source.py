"""F1, Chapter 16, fig:lost-source. Two numbers that lost their provenance as they travelled: the ten to one claim,

which dropped its range until it stood as a hard fact and was corrected by the recount of 2016, and the amoeba
genome, which lost a checkable method and a traceable source and is set aside as unproven.
"""

from _f1_16 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def box(c, x, y, hw, hh, label, lines, fill):
    c.rounded_rect(x - hw, y - hh, x + hw, y + hh, 0.06, color="ink", width=1.0, fill=fill)
    for k, line in enumerate(lines):
        yy = y + 0.18 * (len(lines) - 1) - 0.36 * k
        c.text((x, yy), line, pos="center", size="footnotesize")


@figure("f1-16-lost-source", size=(w(0.9), 2.8), aspect="auto",
        alt="Two rows, each tracing a number from its source on the left to its later use on the right. The top"
            " row, the ten to one claim, starts at a 1972 estimate marked about ten to the fourteen with a wide"
            " range, an arrow marked range dropped leads to a box reading ten to one, a hard fact, and an arrow"
            " marked recount 2016 leads to a box reading about one to one. The bottom row, the amoeba genome,"
            " starts at an old measurement marked rough method, no modern check, an arrow marked source lost leads"
            " to a box reading over two hundred times human, and a mark reads set aside as unproven.")
def lost_source(c):
    xa, xb, xc = 1.9, 5.8, 9.6
    hw, hh = 1.5, 0.7
    ytop, ybot = 5.6, 1.8

    c.text((0.2, ytop + 1.15), "the ten to one claim", pos="right", size="footnotesize")
    box(c, xa, ytop, hw, hh, "", ["1972 estimate:", "100 trillion, a range"], tint("ink", 0.9))
    box(c, xb, ytop, hw, hh, "", ["textbook:", "ten to one, a fact"], "white")
    box(c, xc, ytop, hw, hh, "", ["recount 2016:", "about one to one"], tint("ink", 0.9))
    c.path([(xa + hw + 0.05, ytop), (xb - hw - 0.05, ytop)], color="ink", width=1.0, arrow="->")
    c.text(((xa + xb) / 2, ytop + 0.15), "range dropped", pos="above", size="footnotesize", color="mutedtext")
    c.path([(xb + hw + 0.05, ytop), (xc - hw - 0.05, ytop)], color="ink", width=1.0, arrow="->")
    c.text(((xb + xc) / 2, ytop + 0.15), "recount 2016", pos="above", size="footnotesize", color="mutedtext")

    c.text((0.2, ybot + 1.15), "the amoeba genome", pos="right", size="footnotesize")
    box(c, xa, ybot, hw, hh, "", ["old measurement:", "no modern check"], "white")
    box(c, xb, ybot, hw, hh, "", ["old table:", "200 times human"], "white")
    box(c, xc, ybot, hw, hh, "", ["set aside", "as unproven"], tint("ink", 0.85))
    c.path([(xa + hw + 0.05, ybot), (xb - hw - 0.05, ybot)], color="ink", width=1.0, arrow="->")
    c.text(((xa + xb) / 2, ybot + 0.15), "source lost", pos="above", size="footnotesize", color="mutedtext")
    c.path([(xb + hw + 0.05, ybot), (xc - hw - 0.05, ybot)], color="ink", width=1.0, arrow="->")
    c.text(((xb + xc) / 2, ybot + 0.15), "cannot judge", pos="above", size="footnotesize", color="mutedtext")
