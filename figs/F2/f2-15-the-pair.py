"""F2, Chapter 15, fig:the-pair. One partner mops up added acid, the other mops up added base."""

from _f2_15 import CODE, acid, base, drop, w
from bhb.figlib import figure, tint

PANELS = 2          # one for each step of mech:f2-15-pair
ACIDS = [(-0.75, 0.2), (-0.2, 0.16), (0.55, 0.18), (-0.45, 0.42)]
BASES = [(-0.5, 0.17), (0.15, 0.2), (0.82, 0.24), (0.42, 0.42), (-0.82, 0.45)]


@figure("f2-15-the-pair", size=(w(0.9), 2.75),
        alt="Two panels. In the left panel, labelled an added acid, a drop of hydrogen ions falls into a solution"
            " full of two kinds of particle, the weak acid HA and the conjugate base A minus. An arrow shows a"
            " conjugate base A minus catching a hydrogen ion and becoming HA. A note reads the base mops up the acid."
            " In the right panel, labelled an added base, a drop of hydroxide ions falls in, and an arrow shows a weak"
            " acid HA giving a hydrogen ion to a hydroxide to make water, becoming A minus. A note reads the acid mops"
            " up the base.")
def the_pair(c):
    for x, title, note in ((0, "an added acid", "the base mops up the acid"), (2.45, "an added base", "the acid mops up the base")):
        c.polygon([(x - 1.0, 0), (x + 1.0, 0), (x + 1.0, 1.32), (x - 1.0, 1.32)], fill=tint("water", 0.9), color=None)
        c.segment((x - 1.0, 1.32), (x + 1.0, 1.32), color="water", width=0.9)
        c.path([(x - 1.0, 1.5), (x - 1.0, 0), (x + 1.0, 0), (x + 1.0, 1.5)], width=1.2)
        c.text((x, 2.0), title, pos="above")
        c.text((x, -0.05), note, pos="below", color="accent")
        for a, b in ACIDS:
            acid(c, x + a, b)
        for a, b in BASES:
            base(c, x + a, b)
        drop(c, x - 0.5, 1.7, 0.09, tint("energy", 0.35) if x == 0 else tint("signal", 0.5))
        c.arrow((x - 0.5, 1.56), (x - 0.5, 1.2), width=1.2)
        c.arrow((x - 0.02, 0.98), (x + 0.24, 0.98), color="accent", width=1.6)
    c.label((-0.38, 1.72), r"\mathrm{H^+}", pos="right")
    c.label((2.07, 1.72), r"\mathrm{OH^-}", pos="right")
    # left: A- and H+ make HA
    base(c, -0.72, 0.98)
    c.text((-0.5, 0.98), "+")
    c.circle((-0.28, 0.98), 0.055, fill=tint("energy", 0.35), width=0.8)
    acid(c, 0.52, 0.98)
    c.label((-0.72, 0.85), r"\mathrm{A^-}", pos="below")
    c.label((-0.28, 0.85), r"\mathrm{H^+}", pos="below")
    c.label((0.55, 0.85), r"\mathrm{HA}", pos="below")
    # right: HA and OH- make A- and water
    acid(c, 1.7, 0.98)
    c.text((1.97, 0.98), "+")
    c.circle((2.2, 0.98), 0.085, fill=tint("signal", 0.5), width=0.8)
    base(c, 2.85, 0.98)
    c.text((3.04, 0.98), "+")
    c.circle((3.24, 0.98), 0.085, fill=tint("signal", 0.5), width=0.8)
    c.circle((3.33, 1.05), 0.055, fill=tint("energy", 0.35), width=0.8)
    c.label((1.73, 0.85), r"\mathrm{HA}", pos="below")
    c.label((2.2, 0.85), r"\mathrm{OH^-}", pos="below")
    c.label((2.85, 0.85), r"\mathrm{A^-}", pos="below")
    c.label((3.24, 0.85), r"\mathrm{H_2O}", pos="below")
