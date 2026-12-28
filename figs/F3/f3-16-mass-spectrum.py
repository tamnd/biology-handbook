"""F3, Chapter 16, fig:f3-16-mass-spectrum. The mass spectrum of ethanol with its base peak and its molecular ion."""

from _f3_16 import MASS, axis, ring, scale, sticks
from _f3_kit import CODE, Mol, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-16-mass-spectrum", size=(4.86, 2.6),
        alt="A mass spectrum drawn as vertical lines on an axis marked mass over charge from 10 to 50 along the"
            " page and relative count up the page from 0 to 100. A tall line stands at 31, the base peak, reaching"
            " 100. A line at 45 reaches about 40, a line at 46 reaches about 25 and is ringed and labelled the"
            " molecular ion, mass 46. Shorter lines stand at 29 and 15. A note reads the molecular ion gives the"
            " mass; the gap from 46 to 31 is a lost methyl group of mass 15. A small ethanol structure sits in the"
            " corner.")
def mass_spectrum(c):
    inch(c)
    at = scale(0, 4.2, 10, 50)
    axis(c, 0, 4.2, 0, at, (10, 20, 30, 40, 50), MASS)
    c.segment((0, 0), (0, 1.7), width=0.9)
    for v in (0, 50, 100):
        c.segment((-0.045, 1.55 * v / 100), (0, 1.55 * v / 100), width=0.8)
        c.label((-0.08, 1.55 * v / 100), str(v), pos="left", gap=0)
    c.label((-0.3, 1.8), r"$\text{count}/\%$", pos="right", gap=0)
    sticks(c, at, 0, 1.55, ((15, 7), (29, 24), (31, 100), (45, 40), (46, 25)), hi=(46,), width=2.6)
    ring(c, (at(46), 0.39), 0.085)
    c.text((at(31) + 0.1, 1.5), "the base peak, 31", pos="right", gap=0)
    c.segment((at(46) + 0.06, 0.47), (4.05, 0.85), color="accent", width=0.8)
    lines(c, (4.05, 0.88), "the molecular|ion, 46", pos="above", gap=0, color="accent")
    c.arrow((at(45) - 0.12, 0.2), (at(31) + 0.08, 0.2), color="muted", width=0.9)
    lines(c, ((at(31) + at(45)) / 2, 0.25), "a lost methyl group", pos="above", gap=0, color="muted")
    c.label(((at(31) + at(45)) / 2, 0.44), "$46-31=15$", pos="above", gap=0, color="muted")
    Mol(c, (0.42, 1.12), "C1:CH3 0,0; C2:CH2 C1 0 - 1.5; O1:OH C2 0 - 1.4", b=0.3, width=1.2)
    c.text((0.82, 0.86), "ethanol", pos="center")
