"""F1, Chapter 12, fig:exponential. The same doubling growth on two axes. On a straight scale it hugs the bottom
and then leaps; on a logarithmic scale it is a straight, steady climb. Read every growth curve on a logarithmic
axis before you trust your eye.
"""

import math

from _f1_12 import CODE, w  # noqa: F401
from bhb.figlib import figure

NMAX = 20
VMAX = 2.0 ** NMAX                      # about one million


@figure("f1-12-exponential", size=(w(0.95), 2.2), aspect="equal",
        alt="Two panels side by side, each showing the number of cells against the number of doublings from"
            " zero to twenty. In the left panel the vertical axis is an ordinary straight scale of cell number."
            " The curve hugs the bottom, almost flat, until about the fifteenth doubling, then shoots almost"
            " vertically to the top right corner. In the right panel the vertical axis is logarithmic, marked at"
            " one, a thousand and a million. The same growth is now a straight line climbing steadily from"
            " bottom left to top right at a constant angle. A caption notes that both panels show the same"
            " numbers. The picture shows that a straight axis hides exponential growth until it suddenly leaps,"
            " while a logarithmic axis reveals it as a steady straight climb.")
def exponential(c):
    # the unit of the canvas is one inch
    yb, yt = 0.62, 1.82

    def panel(x0, x1, title, marks, height):
        c.segment((x0, yb), (x1, yb), color="ink", width=1.0)
        c.segment((x0, yb), (x0, yt), color="ink", width=1.0)
        for n in (0, 10, 20):
            x = x0 + (x1 - x0) * n / NMAX
            c.tick((x, yb), (0, -1), length=4)
            c.text((x, yb - 0.17), str(n), pos="center", size="footnotesize", color="mutedtext")
        c.text(((x0 + x1) / 2, yb - 0.36), "\\strut doublings", pos="center", size="footnotesize", color="mutedtext")
        c.text(((x0 + x1) / 2, yt + 0.25), "\\strut " + title, pos="center", size="footnotesize")
        for v, words in marks:
            y = yb + (yt - yb) * height(v)
            c.tick((x0, y), (-1, 0), length=4)
            c.text((x0 - 0.09, y), words, pos="left", size="footnotesize", color="mutedtext", gap=0)
        c.path([(x0 + (x1 - x0) * i / 80, yb + (yt - yb) * height(2.0 ** (i / 4))) for i in range(81)], color="ink",
               width=1.4)

    panel(0.75, 2.3, "straight scale", ((0, "0"), (VMAX, "1 million")), lambda v: v / VMAX)
    panel(3.35, 4.9, "logarithmic scale", ((1, "1"), (1e3, "1000"), (1e6, "1 million")),
          lambda v: math.log10(v) / math.log10(VMAX))
    c.text((2.83, 0.09), "\\strut the same numbers in both panels", pos="center", size="footnotesize", color="mutedtext")
