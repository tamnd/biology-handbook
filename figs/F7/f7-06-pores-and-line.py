"""F7, Chapter 6, fig:f7-06-pores-and-line. Pores of three widths with three proteins at one scale, and the line of elution volume against mass.

The volumes were read from the maker's chromatogram of a Superdex 75 Increase 10/300 GL column (calibration kit, Cytiva).
The radius of a ball is the smallest radius for its mass, 0.066 M^(1/3) nm (Erickson 2009)."""

import numpy as np
from _f7_06 import BLUE, CODE, GREEN, PALE, RED, WET, Plot, inch, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 3.2
NM = 1 / 19.0  # inches in a nanometre
PEAKS = ((75000, 8.45), (43000, 9.43), (29000, 10.86), (13700, 12.90), (6500, 15.36))
SHOWN = ((75000, BLUE), (29000, GREEN), (6500, RED))


def ball(c, x, y, m, col, **kw):
    c.circle((x, y), 0.066 * m ** (1 / 3) * NM, fill=tint(col, 0.45), color=col, width=1.0, **kw)


@figure(
    "f7-06-pores-and-line",
    size=(W, H),
    alt=(
        "Panel a, the skin of a bead with three pores of different width, and balls of three sizes. The largest ball enters only the widest pore, the middle one enters two pores and the smallest one enters all three. A scale bar shows 5 nanometres. "
        "Panel b, elution volume from 8 to 16 millilitres against mass on a scale of tens. Five points lie near a falling straight line, from 6500 with 15.4 millilitres to 75000 with 8.5 millilitres. A dashed line leads from 11.5 millilitres to the line and down to 23400."
    ))
def pores(c):
    inch(c, W, H)
    say(c, 0.0, 3.05, "(a)", pos="right")
    say(c, 2.3, 3.05, "(b)", pos="right")
    top, low = 1.75, 0.62
    edges, x = [(0.02, top)], 0.2
    spans = []
    for wide in (8.0, 5.3, 3.3):
        w = wide * NM
        spans.append((x, x + w))
        edges += [(x, top), (x, low + 0.18), (x + w, low + 0.18), (x + w, top)]
        x += w + 0.21
    edges += [(x, top)]
    c.polygon([(0.02, low - 0.05), *edges, (x, low - 0.05)], fill=PALE, color=None, layer=BACK)
    c.path(edges, width=1.1)
    big, mid, small = SHOWN
    a, b, d = [(p + q) / 2 for p, q in spans]
    ball(c, a, 1.42, *big)
    ball(c, a - 0.04, 0.94, *mid)
    ball(c, b, 1.2, *mid)
    ball(c, a + 0.12, 1.14, *small)
    ball(c, b + 0.02, 0.92, *small)
    ball(c, d, 1.45, *small)
    ball(c, d, 1.0, *small)
    ball(c, 0.72, 2.22, *big)
    ball(c, 1.2, 2.42, *big)
    ball(c, 1.42, 2.08, *mid)
    ball(c, 0.32, 2.5, *mid)
    ball(c, 0.98, 2.02, *small)
    c.arrow((1.75, 2.62), (1.75, 1.95), color="water", width=1.2)
    say(c, 0.9, 0.35, "pores in a bead")
    c.segment((0.72, 0.13), (0.72 + 5 * NM, 0.13), width=1.6)
    say(c, 0.72 + 5 * NM + 0.06, 0.13, "5 nm", pos="right")

    f = Plot(c, (2.72, 0.72, 5.02, 2.62), (5000, 100000), (8, 16), log=True)
    f.axes([5000, 10000, 20000, 50000], [8, 10, 12, 14, 16], "mass (g/mol)", "elution volume (mL)", xnames=["5000", "10{,}000", "20{,}000", "50{,}000"], drop=0.42)
    f.curve(lambda m: 40.435 - 6.623 * np.log10(m), 5600, 78500, color="ink", width=1.3)
    for m, v in PEAKS:
        col = dict(SHOWN).get(m, "ink")
        f.dot(m, v, r=2.8, color=col)
    f.guide((5000, 11.5), (23400, 11.5), (23400, 8))
