"""F3, Chapter 12, fig:f3-12-retro-aldol-sugar. Aldolase cuts fructose 1,6-bisphosphate in five panels."""

from _f3_12 import bisphosphate, dhap, enediol, triose
from _f3_kit import CODE, Mol, dots, f, go, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-12-retro-aldol-sugar", size=(5.29, 3.6),
        alt="Five panels, three above and two below, with the steps lettered, following the cut of"
            " fructose-1,6-bisphosphate. Panel one: the open six-carbon chain stood upright, a phosphate on carbon"
            " one at the top, a ketone carbonyl on carbon two, carbon three marked as the alpha carbon, an O H on"
            " carbon four marked in the accent colour as the beta carbon, and a phosphate on carbon six at the"
            " bottom; a base drawn as B takes the carbon-four O H proton, with two curved arrows. Panel two: the"
            " carbon-four oxygen now an alkoxide with a negative charge, and three curved arrows, one from the"
            " oxygen lone pair down to make a new carbon-to-oxygen double bond, one from the breaking bond between"
            " carbon three and carbon four to the bond between carbon two and carbon three, and one from the"
            " ketone double bond onto its oxygen. Panel three: the chain split into two pieces, the bottom piece"
            " drawn as glyceraldehyde-3-phosphate with an aldehyde on carbon four, and the top piece drawn as an"
            " enolate, with a double bond between carbon two and carbon three and the negative charge on the"
            " carbon-two oxygen. Panel four: a proton landing on carbon three of the top piece, with two curved"
            " arrows, turning the enolate into a ketone. Panel five: the two products side by side,"
            " dihydroxyacetone phosphate on the left and glyceraldehyde-3-phosphate on the right, each labelled"
            " and each with its carbonyl marked. A note reads one six-carbon sugar becomes two three-carbon"
            " sugars, the aldol reaction run backward.")
def retro_aldol_sugar(c):
    inch(c)
    names = ("the sugar", "push down, cut", "two pieces", "take a proton", "two sugars")
    for i, name in enumerate(names):
        x, y = (1.74 * i, 0.0) if i < 3 else (3.0 * (i - 3), -1.88)
        c.text((x, y), f"({'abcde'[i]})~{name}", pos="right", gap=0)
    top = -0.25
    m = bisphosphate(c, (0.8, top), h4=True)
    for n, s in (("C1", "1"), ("C2", "2"), ("C6", "6")):
        c.text(m[n] - (0.12, 0), s, pos="center", color="muted")
    c.text(m["C3"] - (0.48, 0), "alpha", pos="left", gap=0, color="muted")
    c.text(m["C4"] - (0.48, 0), "beta", pos="left", gap=0, color="accent")
    n = Mol(c, m["HX"] + (0.27, -0.24), "D1:B 0,0", base="dna")
    q = n.lone("D1", 120, color="accent")
    push(c, q + (-0.01, 0.04), m["HX"] + (0.09, 0.01), bend=0.07)
    push(c, m.mid("O4", "HX", 0.55) + (0, 0.04), m["O4"] + (0.02, 0.1), bend=0.08)
    m = bisphosphate(c, (2.3, top), o4="O-", far=1.5)
    q = m.lone("O4", 270, color="accent")
    dots(c, m["O4"] + (0.17, -0.01), 0)
    push(c, q + (-0.04, -0.02), m.mid("C4", "O4", 0.45) + (0.0, -0.04), bend=-0.07)
    push(c, m.mid("C3", "C4", 0.5) + (0.04, 0.0), m.mid("C2", "C3", 0.5) + (0.045, 0), bend=-0.11)
    push(c, m.mid("C2", "O2", 0.5) + (0, 0.05), m["O2"] + (0.02, 0.1), bend=0.08)
    m = enediol(c, (4.2, top))
    m.lone("O2", 270, color="accent")
    dots(c, m["O2"] + (0.17, -0.01), 0, "accent")
    c.text((4.95, top - 0.2), "enolate", pos="center", color="muted")
    m = triose(c, (4.2, top - 1.0))
    c.text((4.95, top - 1.0), "G3P", pos="center", color="muted")
    y = -2.2
    m = enediol(c, (0.55, y), far=1.5)
    q = m.lone("O2", 90, color="accent")
    dots(c, m["O2"] + (0.17, -0.01), 0)
    c.label((1.25, y - 0.68), f("H+"), pos="center", color="dna")
    push(c, m.mid("C2", "C3", 0.5) + (0.055, 0.0), (1.15, y - 0.65), bend=0.09)
    push(c, q + (-0.04, 0.02), m.mid("C2", "O2", 0.45) + (0.0, 0.04), bend=0.06)
    go(c, 1.42, 1.72, y - 0.27)
    dhap(c, (2.0, y), hi="C2=O2 O2")
    dhap(c, (3.3, y), hi="C2=O2 O2")
    c.text((3.52, y - 0.77), "DHAP", pos="center")
    c.label((4.05, y - 0.27), "+", pos="center")
    triose(c, (4.5, y), hi="C4=O4 O4")
    c.text((4.68, y - 0.77), "G3P", pos="center")
    lines(c, (2.6, y - 0.95), "one six-carbon sugar becomes two three-carbon sugars:|the aldol reaction run backward", pos="below", gap=0, color="muted")
