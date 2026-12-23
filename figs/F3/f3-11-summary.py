"""F3, Chapter 11, fig:summary. One acyl group, one move, one ladder."""

from _f3_11 import CODE, carbonyl, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three panels. The left panel shows the acyl group R-C double bond O with an open bond, and four small"
       " partners fanning off it labelled O-R ester, N amide, S-R thioester and O-CO-R anhydride. The middle panel"
       " shows the one move: a nucleophile arriving at a carbonyl, a tetrahedral intermediate with a minus charge"
       " on the oxygen, and a product carbonyl with a leaving group departing, labelled add, rest, eliminate. The"
       " right panel shows a short ladder, anhydride at the top, then thioester marked with a star for the cell,"
       " then ester, then amide at the bottom, with a downward arrow labelled acyl transfer runs downhill.")


@figure("f3-11-summary", size=(w(0.97), 3.0), aspect="auto", alt=ALT)
def summary(c):
    # left panel: the acyl group with four partners
    x, y = 1.2, 2.3
    c.label((x - 0.45, y), r"\mathrm{R}", pos="center", size="scriptsize", color="ink")
    c.segment((x - 0.3, y), (x - 0.08, y), color="ink", width=0.8)
    carbonyl(c, (x, y), up=0.4, color="ink", o_size="scriptsize")
    partners = [(0.55, r"\mathrm{O{-}R}", "ester"), (0.2, r"\mathrm{N}", "amide"),
                (-0.2, r"\mathrm{S{-}R}", "thioester"), (-0.55, r"\mathrm{O{-}CO{-}R}", "anhydride")]
    for dy, lab, name in partners:
        c.segment((x + 0.08, y), (x + 0.35, y + dy), color="accent", width=0.7)
        c.label((x + 0.75, y + dy), lab, pos="center", size="scriptsize", color="accent")
    c.text((x, 0.9), "one acyl group,\nfour partners".replace("\n", " "), pos="center", size="scriptsize",
           color="ink")

    # middle panel: the one move
    mx = 3.6
    c.text((mx + 0.45, y + 1.0), "add, rest, eliminate", pos="center", size="scriptsize", color="ink")
    c.arrow((mx, y + 0.5), (mx, y + 0.1), color="accent", width=0.7)
    carbonyl(c, (mx, y), up=0.35, color="ink", o_size="scriptsize")
    c.label((mx - 0.28, y), r"\mathrm{Nu}", pos="center", size="scriptsize", color="accent")
    c.arrow((mx + 0.3, y), (mx + 0.8, y), color="muted", width=0.7)
    c.label((mx + 1.1, y + 0.1), r"\mathrm{O}^{-}", pos="center", size="scriptsize", color="accent")
    c.text((mx + 1.1, y - 0.3), "intermediate", pos="center", size="scriptsize", color="accent")
    c.arrow((mx + 1.4, y), (mx + 1.9, y), color="muted", width=0.7)
    carbonyl(c, (mx + 2.2, y), up=0.35, color="ink", o_size="scriptsize")
    c.label((mx + 2.55, y), r"+\ \mathrm{L^{-}}", pos="center", size="scriptsize", color="mutedtext")

    # right panel: the short ladder
    lx = 7.2
    rungs = [(y + 0.9, "anhydride", False), (y + 0.45, "thioester", True), (y, "ester", False),
             (y - 0.45, "amide", False)]
    for ry, name, star in rungs:
        c.segment((lx, ry), (lx + 1.0, ry), color="ink", width=0.8)
        c.text((lx + 0.5, ry + 0.12), name, pos="center", size="scriptsize",
               color="accent" if star else "ink")
        if star:
            c.text((lx - 0.15, ry), "*", pos="center", size="scriptsize", color="accent")
    c.arrow((lx - 0.5, y + 0.9), (lx - 0.5, y - 0.45), color="accent", width=0.8)
    c.text((lx + 0.5, 0.9), "acyl transfer runs downhill", pos="center", size="scriptsize", color="ink")
