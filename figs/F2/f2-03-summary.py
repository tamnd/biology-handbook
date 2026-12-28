"""F2, Chapter 3, fig:summary. The chapter in one picture: two kinds of bond on one line, and the one energy rule."""

from _f2_03 import ion_ball, w
from _f2_kit import lines
from bhb.figlib import figure, tint


@figure("f2-03-summary", size=(w(0.95), 2.4),
        alt="Three panels. The left panel, ionic bond, shows a sodium plus ion next to a chlorine minus ion with a"
            " pull between them, and a small lattice below. The middle panel, covalent bond, shows two atoms with a"
            " shared pair of dots between them, and single, double and triple bonds listed. The right panel, bond"
            " energy, shows the energy diagram with an up arrow marked breaking costs energy and a down arrow of the"
            " same height marked making gives it back. A line across the bottom joins the ionic and covalent panels"
            " and is labelled one line from even sharing to full taking.")
def summary(c):
    # ---- left: ionic bond
    xa, xb, xc = 0.55, 2.1, 3.9
    c.text((xa, 1.95), "ionic bond")
    ion_ball(c, (xa - 0.38, 1.45), 0.18, r"\mathrm{Na}^{+}")
    ion_ball(c, (xa + 0.36, 1.45), 0.27, r"\mathrm{Cl}^{-}")
    c.arrow((xa - 0.18, 1.45), (xa + 0.07, 1.45), width=0.9, both=True)
    for i in range(4):
        for j in range(3):
            plus = (i + j) % 2 == 0
            c.circle((xa + (i - 1.5) * 0.23, 0.48 + j * 0.23), 0.085 if plus else 0.13, width=0.6,
                     fill=tint("ink", 0.88 if plus else 0.75))
    # ---- middle: covalent bond
    c.text((xb, 1.95), "covalent bond")
    for s in (-1, 1):
        c.circle((xb + 0.27 * s, 1.45), 0.2, width=0.9)
        c.point((xb, 1.45 + 0.05 * s), r=1.6)
    lines(c, (xb, 0.75), r"shared pairs:\\single,\\double, triple")
    # ---- right: bond energy
    c.text((xc, 1.95), "bond energy")
    low, high = 0.45, 1.65
    for y in (low, high):
        c.segment((xc - 0.38, y), (xc + 0.38, y), color="muted", width=0.8)
    c.arrow((xc - 0.2, low), (xc - 0.2, high), color="accent", width=1.1)
    lines(c, (xc - 0.28, 1.05), r"breaking\\costs", pos="left", align="right", color="accent")
    c.arrow((xc + 0.2, high), (xc + 0.2, low), width=1.1)
    lines(c, (xc + 0.28, 1.05), r"making\\gives\\back", pos="right", align="left")
    # ---- the line that joins the two kinds of bond
    c.arrow((0.0, 0.15), (2.7, 0.15), color="muted", width=0.9, both=True)
    c.text((1.35, 0.11), "one line: from even sharing to full taking", pos="below")
