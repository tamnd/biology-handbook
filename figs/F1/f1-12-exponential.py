"""F1, Chapter 12, fig:exponential. The same doubling growth on two axes. On a straight scale it hugs the bottom

and then leaps; on a logarithmic scale it is a straight, steady climb. Read every growth curve on a logarithmic
axis before you trust your eye.
"""

import math

from _f1_12 import CODE, w  # noqa: F401
from bhb.figlib import figure

NMAX = 20
VMAX = 2.0 ** NMAX                      # about one million


@figure("f1-12-exponential", size=(w(0.95), 2.3), aspect="auto",
        alt="Two panels side by side, each the number of cells against the number of doublings from zero to"
            " twenty. In the left panel the vertical axis is an ordinary straight scale up to one million. The"
            " curve hugs the bottom, almost flat, until about the fifteenth doubling, then shoots almost vertically"
            " to the top right. In the right panel the vertical axis is logarithmic, marked at one, a thousand and"
            " a million. The same growth is a straight line climbing steadily at a constant angle. A caption notes"
            " both panels show the same numbers. The picture shows that a straight axis hides exponential growth"
            " until it suddenly leaps, while a logarithmic axis reveals a steady straight climb.")
def exponential(c):
    yb, yt = 6, 36

    def panel(x0, x1, title, logy):
        # Axes.
        c.segment((x0, yb), (x1, yb), color="ink", width=1.0)
        c.segment((x0, yb), (x0, yt), color="ink", width=1.0)
        for n in (0, 10, 20):
            x = x0 + (x1 - x0) * (n / NMAX)
            c.tick((x, yb), (0, -1), length=2.0)
            c.text((x, yb - 2.6), str(n), pos="below", size="footnotesize", color="mutedtext")
        c.text(((x0 + x1) / 2, yb - 7), "doublings", pos="below", size="footnotesize", color="mutedtext")
        c.text(((x0 + x1) / 2, yt + 1.5), title, pos="above", size="footnotesize")

        def Y(v):
            if logy:
                return yb + (yt - yb) * (math.log10(v) / 6.0)
            return yb + (yt - yb) * (v / VMAX)

        if logy:
            for v, lab in ((1.0, "1"), (1.0e3, "1000"), (1.0e6, "1 million")):
                y = Y(v)
                c.tick((x0, y), (-1, 0), length=2.0)
                c.text((x0 - 2.6, y), lab, pos="left", size="footnotesize", color="mutedtext")
        else:
            for v, lab in ((0.0, "0"), (VMAX, "1 million")):
                y = yb if v == 0 else yt
                c.tick((x0, y), (-1, 0), length=2.0)
                c.text((x0 - 2.6, y), lab, pos="left", size="footnotesize", color="mutedtext")

        pts = []
        for i in range(0, 4 * NMAX + 1):
            n = i / 4.0
            v = 2.0 ** n
            pts.append((x0 + (x1 - x0) * (n / NMAX), Y(max(v, 1.0))))
        c.path(pts, color="ink", width=1.2)

    panel(3.0, 11.5, "straight scale", logy=False)
    panel(16.5, 25.0, "logarithmic scale", logy=True)
    c.text((14.0, yt + 1.5), "same numbers", pos="above", size="footnotesize", color="mutedtext")
