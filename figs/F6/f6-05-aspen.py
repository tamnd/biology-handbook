"""F6, Chapter 5, fig:f6-05-aspen (06). The 19 rows of the table of 1922, the fitted line, and the line read too far."""

import math

from _f6_05 import fit, plots, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.30
X0, X1, Y0, Y1 = 0.62, 5.12, 0.52, 2.98          # the corners of the plot on the page
AX, AY = 8.0, 3.4                                # powers of ten on the two axes
P = plots()
A, B = fit(P)
assert len(P) == 19 and P[0] == (1, 4.375) and P[-1] == (240, 27)


def at(area, species):
    return X0 + (X1 - X0) * math.log10(area) / AX, Y0 + (Y1 - Y0) * math.log10(species) / AY


def line(area):
    return math.exp(A + B * math.log(area))


assert round(line(25e6)) == 1391


@figure("f6-05-aspen", size=(W, H), aspect="equal",
        alt="Number of species against area, both axes with steps of a factor of ten. Nineteen dots climb from 4.4 "
            "species at 1 square metre to 27 at 240, close to a solid line. The line goes on dashed to 25 million "
            "square metres, where it stands at 1,391 species. A bar at the same area reaches from 80 to 100 species.")
def aspen(c):
    c.view(0, W, 0, H)
    a, b = at(1, 1)[0], at(240, 1)[0]
    c.polygon([(a, Y0), (b, Y0), (b, Y1), (a, Y1)], fill=tint("wall", 0.82), color=None)
    c.arrow((X0, Y0), (X1 + 0.1, Y0), width=0.6)
    c.arrow((X0, Y0), (X0, Y1 + 0.1), width=0.6)
    for k in range(0, 9):
        x = at(10 ** k, 1)[0]
        c.segment((x, Y0), (x, Y0 - 0.05), width=0.6)
        if k % 2 == 0:
            c.label((x, Y0 - 0.15), "1" if k == 0 else f"10^{{{k}}}", pos="center")
    for v in (1, 10, 100, 1000):
        y = at(1, v)[1]
        c.segment((X0 - 0.05, y), (X0, y), width=0.6)
        c.label((X0 - 0.07, y), str(v) if v < 1000 else "10^{3}", pos="left")
    c.segment(at(1, line(1)), at(240, line(240)), color="accent", width=1.6)
    c.segment(at(240, line(240)), at(25e6, line(25e6)), color="accent", width=1.3, dash="dashed")
    for p in P:
        c.circle(at(*p), 0.032, fill="white", color="ink", width=0.9, n=24)
    x, y = at(25e6, line(25e6))
    c.circle((x, y), 0.045, fill="accent", color="accent", width=0.8, n=24)
    c.text((x - 0.10, y + 0.06), r"\strut 1,391 on the line", pos="left", color="accent")
    lo, hi = at(25e6, 80)[1], at(25e6, 100)[1]
    c.polygon([(x - 0.05, lo), (x + 0.05, lo), (x + 0.05, hi), (x - 0.05, hi)], fill="ink", color="ink", width=0.6)
    say(c, x - 0.10, (lo + hi) / 2, "fewer than 100 in truth", pos="left")
    c.segment((x, Y0), (x, lo - 0.03), color="muted", width=0.6, dash="dotted")
    c.segment((x, hi + 0.03), (x, y - 0.06), color="muted", width=0.6, dash="dotted")
    say(c, x, Y0 + 0.14, "\\qty{25}{km^2}" if False else "25 km\\textsuperscript{2}", pos="left")
    say(c, (a + b) / 2, Y1 - 0.12, "the squares")
    say(c, X0 - 0.52, Y1 + 0.20, "number of species", pos="right")
    say(c, (X0 + X1) / 2, 0.13, "area in m\\textsuperscript{2}")
