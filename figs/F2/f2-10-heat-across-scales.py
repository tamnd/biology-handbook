"""F2, Chapter 10, fig:heat-across-scales. A log ladder of enthalpy change, from ATP to burning glucose."""

import math

from _f2_10 import CODE, w  # noqa: F401
from bhb.figlib import figure

Y0, Y1 = 0.45, 3.2          # y at log10 = 1 and log10 = 4
PER = (Y1 - Y0) / 3.0       # y per decade


def y(v):
    return Y0 + (math.log10(v) - 1) * PER


@figure("f2-10-heat-across-scales", size=(w(1), 3.4), aspect="auto",
        alt="A vertical ladder of enthalpy change in kilojoules per mole, climbing by factors of ten from about ten up"
            " to about ten thousand. Near the bottom, at about 30, a line marked ATP giving up its energy to the cell."
            " In the middle, at a few hundred, a band marked a single chemical bond and the burning of methane. Near"
            " the top, at about 2800, a line marked burning one mole of glucose. An arrow on the right shows that the"
            " cell releases the large energy of glucose in many small ATP-sized steps rather than all at once.")
def heat_across_scales(c):
    xa = 1.0
    c.arrow((xa, Y0 - 0.1), (xa, Y1 + 0.25), color="ink", width=0.8)
    c.text((xa - 0.1, Y1 + 0.3), "kJ/mol", pos="left", size="footnotesize", color="ink")
    for p in (1, 2, 3, 4):
        yy = Y0 + (p - 1) * PER
        c.segment((xa - 0.08, yy), (xa, yy), color="ink", width=0.7)
        c.label((xa - 0.12, yy), f"10^{{{p}}}", pos="left", size="footnotesize", color="ink", tick=True)
    xr = 3.5
    # band for a bond and methane, a few hundred
    c.region([(xa, y(150)), (xr, y(150)), (xr, y(900)), (xa, y(900))], color="muted", k=0.45)
    c.text((xa + 0.15, y(370)), "a single bond,", pos="right", size="footnotesize", color="mutedtext")
    c.text((xa + 0.15, y(270)), "burning methane", pos="right", size="footnotesize", color="mutedtext")
    # ATP line
    c.path([(xa, y(30)), (xr, y(30))], color="ink", width=1.0)
    c.text((xa + 0.15, y(30) + 0.14), "ATP in the cell", pos="right", size="footnotesize", color="ink")
    # glucose line
    c.path([(xa, y(2800)), (xr, y(2800))], color="ink", width=1.0)
    c.text((xa + 0.15, y(2800) + 0.14), "burning one mole of glucose", pos="right", size="footnotesize", color="ink")
    # right side: many small steps from glucose down to ATP
    xs0, xs1 = 3.9, 4.9
    n = 8
    pts = [(xs0, y(2800))]
    for i in range(1, n + 1):
        yy = y(2800) + (y(30) - y(2800)) * i / n
        pts.append((pts[-1][0], yy))
        pts.append((xs0 + (xs1 - xs0) * i / n, yy))
    c.path(pts, color="accent", width=0.9)
    c.arrow(pts[-2], pts[-1], color="accent", width=0.9)
    c.text((4.4, y(2800) + 0.1), "many small", pos="center", size="footnotesize", color="accent")
    c.text((4.75, y(300)), "ATP-sized steps", pos="center", size="footnotesize", color="accent")
