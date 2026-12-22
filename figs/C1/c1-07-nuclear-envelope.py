"""C1, Chapter 7, fig:nuclear-envelope (02-the-envelope-and-its-gates.md). A cutaway of the edge of a nucleus: two
membranes with a thin gap, the outer one flowing into the rough endoplasmic reticulum with its ribosomes, the lamina
mesh under the inner membrane, pores where the two membranes join, and the DNA thread pressed against the lamina. The
membranes and the lamina are drawn far too thick. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import DNA, HISTONE, SKIN

CODE = "C1"

OUT, INN = 1.3, 0.0        # the heights of the outer and inner membranes
PORES = (-6.5, 1.5)        # where the two membranes join round a channel
GAP = 0.9                  # the half width of a pore channel


def band(c, xs, y, color):
    """A membrane drawn as a thick band along the heights y, broken over each pore."""
    pts = []
    for x in xs:
        if any(abs(x - px) < GAP for px in PORES):
            if len(pts) > 1:
                c.polyline(pts, color=color, width=4.0)
            pts = []
            continue
        pts.append((x, y))
    if len(pts) > 1:
        c.polyline(pts, color=color, width=4.0)


@figure("c1-07-nuclear-envelope", size=(4.77, 2.9),
        alt="A cut through the edge of a nucleus. Two thick parallel membranes with a thin gap. The outer membrane "
            "flows right into a folded rough endoplasmic reticulum dotted with ribosomes. A criss-cross lamina mesh "
            "lines the inner membrane. At two places the membranes join around a pore. The DNA thread lies inside, "
            "some of it against the lamina.")
def nuclear_envelope(c):
    xs = np.linspace(-11, 5.5, 180)
    band(c, xs, OUT, SKIN)
    band(c, np.linspace(-11, 10.5, 220), INN, SKIN)
    # The two membranes join round each pore, leaving a channel; a protein ring stands in it.
    for px in PORES:
        c.spline([(px - GAP, OUT), (px - GAP - 0.1, 0.65), (px - GAP + 0.1, INN)], color=SKIN, width=4.0)
        c.spline([(px + GAP, OUT), (px + GAP + 0.1, 0.65), (px + GAP - 0.1, INN)], color=SKIN, width=4.0)
        c.rounded_rect(px - GAP - 0.1, INN - 0.2, px - GAP + 0.35, OUT + 0.1, 0.1,
                       fill=tint(HISTONE, 0.5), color=HISTONE, width=0.7)
        c.rounded_rect(px + GAP - 0.35, INN - 0.2, px + GAP + 0.1, OUT + 0.1, 0.1,
                       fill=tint(HISTONE, 0.5), color=HISTONE, width=0.7)
    c.text((PORES[0], OUT + 0.9), "pore", pos="above")
    c.segment((PORES[0], OUT + 0.8), (PORES[0], OUT + 0.2), color="muted", width=0.6)

    # The perinuclear gap between the two membranes.
    c.text((-9.2, (OUT + INN) / 2), "gap", pos="left", size="footnotesize", color="muted")

    # The lamina: a fine criss-cross mesh just under the inner membrane.
    for x in np.arange(-10.5, 10, 1.1):
        c.segment((x, INN - 0.2), (x + 1.0, INN - 1.2), color=HISTONE, width=0.6)
        c.segment((x + 1.0, INN - 0.2), (x, INN - 1.2), color=HISTONE, width=0.6)
    c.text((-10.6, INN - 0.7), "lamina", pos="left", size="footnotesize", color=HISTONE)

    # The rough endoplasmic reticulum: the outer membrane flows on into folded sheets with ribosomes.
    for i, y0 in enumerate((OUT, OUT + 1.0, OUT + 2.0)):
        pts = np.stack([np.linspace(5.0, 10.5, 40),
                        y0 + 0.35 * np.sin(np.linspace(0, 3 * np.pi, 40))], axis=1)
        c.polyline(pts, color=SKIN, width=2.2)
        for x in np.linspace(5.6, 10.0, 7):
            yy = y0 + 0.35 * np.sin((x - 5.0) / 5.5 * 3 * np.pi) + (0.3 if i == 2 else -0.3)
            c.point((x, yy), color="rna", r=1.6)
    c.text((8.0, OUT + 3.0), "rough ER", pos="above", color=SKIN, size="footnotesize")
    c.text((10.2, OUT - 0.3), "ribosomes", pos="right", size="footnotesize", color="rna")

    # The DNA thread inside, some pressed against the lamina.
    for y, amp in ((INN - 1.9, 0.5), (INN - 2.8, 0.6)):
        c.polyline(np.stack([np.linspace(-10, 10, 120),
                             y + amp * np.sin(np.linspace(0, 9 * np.pi, 120))], axis=1), color=DNA, width=1.0)
    c.text((10.3, INN - 1.9), "DNA", pos="right", size="footnotesize", color=DNA)

    c.text((-9.5, OUT + 2.6), "cytoplasm", pos="center", color="muted", size="footnotesize")
    c.text((-9.5, INN - 3.4), "nucleus", pos="center", color="muted", size="footnotesize")
    c.label((0, INN - 3.9), r"\itshape not to scale", pos="below", math=False, color="muted")
