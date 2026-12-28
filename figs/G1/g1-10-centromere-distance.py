"""G1, Chapter 10, fig:centromere-distance. A worked illustration, with round numbers, of how the share of
second-division asci gives the distance from a gene to its centromere. The counts are invented for the illustration,
not data from a cross.
"""

from _g1_10 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-10-centromere-distance", size=(w(0.95), 2.9), aspect="auto",
        alt="A horizontal bar standing for one hundred scored asci. The left part, seventy units wide and lightly"
            " shaded, is labelled first-division asci, 4:4, count 70. The right part, thirty units wide and shaded in"
            " the accent colour, is labelled second-division asci, 2:2:2:2, count 30. Below the bar a line of"
            " arithmetic reads: distance equals one half times thirty over one hundred times one hundred, equals 15"
            " map units. A small note reads worked illustration, invented counts.")
def centromere_distance(c):
    x0, x1, y, h = 1.0, 9.0, 3.4, 0.7
    split = x0 + (x1 - x0) * 0.70
    c.rounded_rect(x0, y, split, y + h, 0.04, color="ink", width=1.0, fill=tint("ink", 0.88))
    c.rounded_rect(split, y, x1, y + h, 0.04, color="ink", width=1.0, fill=tint("accent", 0.35))
    # counts inside
    c.text(((x0 + split) / 2, y + h / 2), "70", pos="center", size="footnotesize")
    c.text(((split + x1) / 2, y + h / 2), "30", pos="center", size="footnotesize")
    # labels above
    c.text(((x0 + split) / 2, y + h + 0.5), "first-division asci", pos="center", size="footnotesize")
    c.text(((x0 + split) / 2, y + h + 0.15), "4 : 4", pos="center", size="footnotesize", color="mutedtext")
    c.text(((split + x1) / 2, y + h + 0.5), "second-division asci", pos="center", size="footnotesize")
    c.text(((split + x1) / 2, y + h + 0.15), "2 : 2 : 2 : 2", pos="center", size="footnotesize", color="mutedtext")
    c.text((5.0, y - 0.35), "100 asci scored", pos="center", size="footnotesize", color="mutedtext")
    # the arithmetic
    c.text((5.0, y - 0.95), "distance = (1/2) $\\times$ (30 / 100) $\\times$ 100 = 15 map units",
           pos="center", size="footnotesize")
    c.text((5.0, y - 1.35), "worked illustration, invented counts", pos="center",
           size="footnotesize", color="mutedtext")
