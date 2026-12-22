"""C1, Chapter 7, fig:pore-cutaway (02-the-envelope-and-its-gates.md). A nuclear pore in two views: face on, a ring of
eight repeated blocks around a central opening; and cut through, spanning both membranes, with fibrils on the cytoplasm
side, a basket on the nucleus side, and a filled central channel, the sieve. About thirty kinds of nucleoporin, many
copies, eightfold symmetry (ori2013, mmegias). The paper's own figures are not copied. A drawing of our own, not to
scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import HISTONE, SKIN

CODE = "C1"


@figure("c1-07-pore-cutaway", size=(4.25, 2.5), panels=2,
        alt="Two views of a nuclear pore. Face on, eight blocks sit in a ring around a central opening. Cut through, "
            "the pore spans the two membranes of the envelope, with fibrils reaching into the cytoplasm above and a "
            "basket hanging into the nucleus below, and the central channel filled with a tangle, the sieve.")
def pore_cutaway(a, b):
    # Left: the pore seen face on from the cytoplasm, eight blocks round a central opening.
    a.circle((0, 0), 2.1, color="muted", width=0.7, dash="dashed")
    for k in range(8):
        ang = np.pi / 2 + k * np.pi / 4
        cx, cy = 1.5 * np.cos(ang), 1.5 * np.sin(ang)
        a.circle((cx, cy), 0.42, fill=tint(HISTONE, 0.5), color=HISTONE, width=0.9)
    a.circle((0, 0), 0.7, fill="white", color="muted", width=0.8)
    a.text((0, -2.7), "a ring of eight", pos="below")

    # Right: the pore cut through, spanning both membranes.
    out, inn = 0.75, -0.75
    for y in (out, inn):
        b.segment((-2.6, y), (-0.8, y), color=SKIN, width=3.0)
        b.segment((0.8, y), (2.6, y), color=SKIN, width=3.0)
    # the two necks of the pore joining the membranes round the channel
    for sx in (-1, 1):
        b.spline([(sx * 0.8, out + 0.1), (sx * 1.0, 0), (sx * 0.8, inn - 0.1)],
                 fill=tint(HISTONE, 0.5), color=HISTONE, width=1.0, closed=False)
        b.segment((sx * 0.8, out + 0.1), (sx * 0.8, inn - 0.1), color=HISTONE, width=2.6)
    # the sieve: a hatched tangle filling the central channel
    for t in np.linspace(-0.6, 0.6, 7):
        b.segment((t, inn), (t + 0.3, out), color="muted", width=0.6)
        b.segment((t + 0.3, inn), (t, out), color="muted", width=0.6)
    # fibrils reaching up into the cytoplasm, a basket hanging into the nucleus
    for sx in (-0.6, 0.0, 0.6):
        b.polyline([(sx, out), (sx * 1.3, out + 0.7), (sx * 1.1, out + 1.2)], color=HISTONE, width=0.9)
    b.spline([(-0.7, inn), (-0.5, inn - 1.1), (0, inn - 1.3)], color=HISTONE, width=0.9)
    b.spline([(0.7, inn), (0.5, inn - 1.1), (0, inn - 1.3)], color=HISTONE, width=0.9)
    b.segment((-0.45, inn - 0.55), (0.45, inn - 0.55), color=HISTONE, width=0.7)
    b.text((0, out + 1.6), "cytoplasm", pos="above", color="muted", size="footnotesize")
    b.text((0, inn - 2.0), "nucleus", pos="below", color="muted", size="footnotesize")
    b.text((2.2, 0.0), "the sieve", pos="right")
