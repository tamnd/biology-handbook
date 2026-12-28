"""F2, Chapter 3, fig:ionic-transfer. Sodium gives its outer electron to chlorine; both reach a full shell and the
opposite charges pull together."""

from _f2_03 import dots_on_ring, ion_ball, w
from bhb.figlib import figure


@figure("f2-03-ionic-transfer", size=(w(0.85), 1.6),
        alt="On the left, a sodium atom with one dot in its outer ring and a chlorine atom with seven dots in its"
            " outer ring. A curved arrow carries the single dot from the sodium to the gap in the chlorine ring. On"
            " the right, the sodium is now a smaller circle marked with a plus sign and no outer dot, and the chlorine"
            " is a larger circle marked with a minus sign and a full ring of eight dots. The two are drawn close"
            " together, pulling on each other.")
def ionic_transfer(c):
    na, cl = (0.0, 0.0), (1.2, 0.0)                    # two neutral atoms
    for p, r, name, slots in ((na, 0.3, "Na", [90]), (cl, 0.36, "Cl", [0, 45, 90, 135, 225, 270, 315])):
        c.circle(p, r, color="ink", width=0.9)
        c.text(p, name)
        dots_on_ring(c, p, r, slots)
    # the handover, into the gap that faces the sodium
    c.spline([(0.06, 0.36), (0.38, 0.52), (0.68, 0.36), (0.82, 0.05)], color="accent", width=1.0, arrow="->")
    c.arrow((1.8, 0.0), (2.35, 0.0), color="ink", width=1.1)
    nap, clm = (2.75, 0.0), (3.55, 0.0)                # the two ions, close together
    ion_ball(c, nap, 0.21, r"\mathrm{Na}^{+}")
    ion_ball(c, clm, 0.42, r"\mathrm{Cl}^{-}")
    dots_on_ring(c, clm, 0.42, range(0, 360, 45))
    c.text((3.3, -0.5), "they pull together", pos="below")
