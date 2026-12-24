"""F3, Chapter 15, fig:glycosidic. One bond, two chains: the same sugar and the same bond, set two ways."""

from _f3_15 import sugar_ring, w
from bhb.figlib import figure

ALT = "Two drawings, one above the other. The top drawing: two glucose rings side by side, the left one with an O H on its anomeric carbon marked, the right one offering a hydroxyl, a reaction arrow labelled condensation, lose water joining them through a bridging oxygen to make a two-sugar molecule, with a water molecule leaving; the joining oxygen is labelled the glycosidic bond, an acetal. The reverse arrow is labelled hydrolysis, add water. The bottom drawing: two long chains of glucose rings. The upper chain is drawn as a loose helix labelled starch, bonds that a human enzyme can cut. The lower chain is drawn as straight flat ribbons packed side by side labelled cellulose, bonds that a human enzyme cannot cut. A caption reads one bond, two chains: the same sugar and the same bond, set two ways."


@figure("f3-15-glycosidic", size=(w(1.0), 3.4), aspect="auto", alt=ALT)
def glycosidic(c):
    # top: two rings joining
    yt = 4.5
    sugar_ring(c, 1.0, yt, r=0.34)
    c.label((1.5, yt - 0.25), r"\mathrm{O\,H}", pos="center", size="scriptsize", color="accent")
    c.arrow((2.1, yt + 0.07), (3.7, yt + 0.07), color="ink", width=0.9)
    c.arrow((3.7, yt - 0.07), (2.1, yt - 0.07), color="ink", width=0.9)
    c.text((2.9, yt + 0.32), "condensation, lose water", pos="center", size="scriptsize", color="mutedtext")
    c.text((2.9, yt - 0.34), "hydrolysis, add water", pos="center", size="scriptsize", color="mutedtext")
    c.label((2.9, yt + 0.62), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="accent")
    sugar_ring(c, 4.4, yt, r=0.34)
    c.label((4.9, yt), r"\mathrm{O}", pos="center", size="scriptsize", color="accent")
    sugar_ring(c, 5.4, yt, r=0.34)
    c.text((5.2, yt - 0.7), "the glycosidic bond, an acetal", pos="center", size="scriptsize", color="accent")
    # bottom: two chains
    yb = 2.4
    # starch: a loose helix
    hx = [(0.8 + 0.5 * k, yb + 0.25 * ((-1) ** k)) for k in range(8)]
    c.spline(hx, color="accent", width=1.1)
    for p in hx:
        c.circle(p, 0.1, color="ink", width=0.7, fill="white")
    c.text((2.6, yb - 0.55), "starch, bonds a human enzyme can cut", pos="center", size="scriptsize", color="ink")
    # cellulose: straight packed ribbons
    for row in range(2):
        yy = 1.1 - 0.25 * row
        c.segment((0.8, yy), (4.4, yy), color="accent", width=1.1)
        for k in range(8):
            c.circle((0.9 + 0.45 * k, yy), 0.08, color="ink", width=0.7, fill="white")
    c.text((2.6, 0.45), "cellulose, bonds a human enzyme cannot cut", pos="center", size="scriptsize", color="ink")
    c.text((5.2, 0.6), "one bond, two chains:\nthe same sugar,\nset two ways".replace("\n", " "),
           pos="center", size="scriptsize", color="mutedtext")
