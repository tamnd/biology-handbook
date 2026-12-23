"""F2, Chapter 3, fig:ionic-transfer. Sodium gives its outer electron to chlorine; both reach a full shell and the
opposite charges pull together."""

from _f2_03 import CODE, dots_on_ring, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-03-ionic-transfer", size=(w(0.85), 2.2), aspect="auto",
        alt="On the left, a sodium atom with one dot in its outer ring and a chlorine atom with seven dots in its"
            " outer ring. A curved arrow carries the single dot from the sodium to the gap in the chlorine ring. On"
            " the right, the sodium is now a smaller circle marked with a plus sign and no outer dot, and the chlorine"
            " is a larger circle marked with a minus sign and a full ring of eight dots. The two are drawn close"
            " together, pulling on each other.")
def ionic_transfer(c):
    # left: two neutral atoms
    na = (0.0, 0.0)
    cl = (1.5, 0.0)
    c.circle(na, 0.3, color="ink", width=0.8)
    c.text(na, "Na", pos="center")
    dots_on_ring(c, na, 0.3, [90])
    c.circle(cl, 0.36, color="ink", width=0.8)
    c.text(cl, "Cl", pos="center")
    dots_on_ring(c, cl, 0.36, [0, 45, 90, 135, 225, 270, 315])     # gap at 180, facing the sodium
    # the handover
    c.spline([(0.1, 0.34), (0.55, 0.58), (1.1, 0.42), (1.18, 0.1)], color="accent", width=0.9, arrow="->")
    # the transformation
    c.arrow((2.35, 0.0), (3.0, 0.0), color="ink", width=1.0)
    # right: the two ions, close together
    nap = (3.75, 0.0)
    clm = (4.6, 0.0)
    c.circle(nap, 0.22, color="ink", width=0.9)
    c.label(nap, r"\mathrm{Na}^{+}", pos="center", size="footnotesize")
    c.circle(clm, 0.4, color="ink", width=0.9)
    c.label(clm, r"\mathrm{Cl}^{-}", pos="center", size="footnotesize")
    dots_on_ring(c, clm, 0.4, [0, 45, 90, 135, 180, 225, 270, 315])
    c.text((4.17, -0.6), "they pull together", pos="center", size="footnotesize", color="mutedtext")
