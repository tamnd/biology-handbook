"""M2, Chapter 4, fig:m2-04-earning. How an oxidation is caught in a phosphate: steps 6 and 7."""

from _m2_04 import bond, coin, enzyme, frame, inch, oxygen, phos, pills, square
from bhb.figlib import figure

PANELS = 4
R, X = 0.1, -0.36


def sugar(c, y=0.0):
    """The chain with carbon 3|4 at the left, above the sulfur, and the phosphate that stays at the right."""
    ps = pills(c, (X, y), 0.37, r=R)
    q = ps[2] + (0, 0.27)
    bond(c, ps[2], q)
    phos(c, q, 0.085)
    return ps


def holder(c, sulfur=True):
    """The enzyme below, with its sulfur."""
    enzyme(c, (0, -0.95), 1.12, 0.62)
    if sulfur:
        c.path([(X, -0.79), (X, -0.59)], color="protein", width=1.1)
        c.label((X, -0.51), r"\mathrm{S}", pos="center")


@figure("m2-04-earning", size=(5.29, 2.05), panels=PANELS, alt="Four panels: the sugar bound to a sulfur of the"
        " enzyme, the same after its hydride went to NAD, a phosphate in the place of the sulfur, and the phosphate"
        " handed to ADP on a second enzyme.")
def draw(a, b, d, e):
    for c in (a, b, d, e):
        inch(c)
        frame(c, -0.6, -1.28, 0.6, 0.4)
        ps = sugar(c)
        p = ps[0]
        if c is a:
            c.path([p + (-0.03, 0.06), p + (-0.10, 0.22)], color="ink", width=1.0, layer=1)
            c.path([p + (0.04, 0.06), p + (0.10, 0.22)], color="ink", width=1.0, layer=1)
            c.label(p + (-0.13, 0.28), r"\mathrm{OH}", pos="center")
            c.label(p + (0.11, 0.28), r"\mathrm{H}", pos="center")
        else:
            oxygen(c, p, p + (0, 0.28), R)
        if c in (a, b):
            holder(c)
            bond(c, p, (X, -0.43))
            square(c, (0.06, -0.47), c is b, word="right")
    a.spline([(X + 0.18, 0.30), (-0.13, 0.16), (-0.16, -0.18), (0.0, -0.38)], color="muted", width=1.1, arrow="->")
    holder(d)
    q = (X, -0.23)
    bond(d, (X, 0), q)
    phos(d, q, 0.085)
    enzyme(e, (0, -0.95), 1.12, 0.62, 0.86)
    coin(e, (-0.12, -0.50), 2, r=0.085, word=None)
    e.arrow((0.0, -0.50), (0.22, -0.50), color="ink", width=1.0)
    coin(e, (0.34, -0.50), 3, r=0.085, word=None)
    e.circle((X, -0.23), 0.085, color="muted", width=0.8, dash="dashed")
    e.path([(X, -0.1), (X, -0.145)], color="muted", width=0.8)
    e.spline([(X, -0.33), (-0.33, -0.46), (-0.23, -0.50)], color="muted", width=0.9, arrow="->")
    a.caption, b.caption, d.caption, e.caption = "on the sulfur", "electrons gone", "phosphate in", "first ATP"
