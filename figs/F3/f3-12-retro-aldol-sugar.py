"""F3, Chapter 12, fig:retro-aldol-sugar. Aldolase cuts fructose-1,6-bisphosphate, in five numbered panels."""

from _f3_12 import CODE, double_bond, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Five panels, left to right, with the steps numbered, following the cut of fructose-1,6-bisphosphate. Panel"
       " one: the open six-carbon chain stood upright, a phosphate on carbon one at the top, a ketone carbonyl on"
       " carbon two, carbon three marked as the alpha carbon, an O H on carbon four marked in the accent colour as the"
       " beta carbon, and a phosphate on carbon six at the bottom; a base drawn as B reaches for the carbon-four O H"
       " proton. Panel two: the carbon-four oxygen now an alkoxide with a negative charge, and two curved arrows, one"
       " from the oxygen lone pair down to make a new carbon-to-oxygen double bond and one from the carbon three to"
       " carbon four bond breaking away. Panel three: the chain split into two pieces, the bottom piece drawn as"
       " glyceraldehyde-3-phosphate with an aldehyde on carbon four, and the top piece drawn as an enolate with the"
       " charge shared between carbon three and the carbon-two oxygen. Panel four: a proton landing on carbon three of"
       " the top piece, turning the enolate into a ketone. Panel five: the two products side by side, dihydroxyacetone"
       " phosphate on the left and glyceraldehyde-3-phosphate on the right, each labelled and each with its carbonyl"
       " marked. A note reads one six-carbon sugar becomes two three-carbon sugars, the aldol reaction run backward.")

PANELS = 5

# the carbon heights down the upright chain
Y = {1: 2.15, 2: 1.8, 3: 1.45, 4: 1.1, 5: 0.75, 6: 0.4}


def _chain(c, x, cut=False):
    for n in (1, 2, 3, 4, 5, 6):
        c.point((x, Y[n]), color="ink", r=1.2)
    for a, b in ((1, 2), (2, 3), (4, 5), (5, 6)):
        c.segment((x, Y[a]), (x, Y[b]), color="ink", width=0.8)
    if not cut:
        c.segment((x, Y[3]), (x, Y[4]), color="ink", width=0.8)


@figure("f3-12-retro-aldol-sugar", size=(w(1), 2.3), panels=5, cols=5, alt=ALT)
def retro_aldol_sugar(cs):
    # panel 1: the whole chain, base reaches the C4 OH
    a = cs[0]
    a.text((0.05, 2.45), "1", pos="left", size="small", color="accent")
    _chain(a, 0.6)
    a.text((0.3, Y[1]), "P", pos="center", size="scriptsize", color="mutedtext")
    double_bond(a, (0.74, Y[2]), (1.0, Y[2]), color="ink", width=0.7)
    a.label((1.14, Y[2]), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    a.label((0.95, Y[3] + 0.12), r"\alpha", pos="center", size="scriptsize", color="accent")
    a.label((1.0, Y[4]), r"\mathrm{OH}", pos="left", size="scriptsize", color="accent")
    a.segment((0.66, Y[4]), (0.96, Y[4]), color="ink", width=0.7)
    a.text((0.3, Y[6]), "P", pos="center", size="scriptsize", color="mutedtext")
    a.label((1.3, Y[4] - 0.26), r"\mathrm{B}", pos="center", size="scriptsize", color="accent")
    push(a, (1.16, Y[4]), (1.28, Y[4] - 0.1), (1.25, Y[4] - 0.2))
    a.caption = "the sugar"

    # panel 2: the alkoxide pushes down, the C3-C4 bond breaks
    b = cs[1]
    b.text((0.05, 2.45), "2", pos="left", size="small", color="accent")
    _chain(b, 0.6, cut=True)
    double_bond(b, (0.74, Y[2]), (1.0, Y[2]), color="ink", width=0.7)
    b.label((1.14, Y[2]), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    b.label((1.0, Y[4]), r"\mathrm{O}", pos="left", size="scriptsize", color="accent")
    b.label((1.24, Y[4] + 0.18), r"-", pos="center", size="scriptsize", color="accent")
    b.segment((0.66, Y[4]), (0.96, Y[4]), color="ink", width=0.7)
    lone_pair(b, (1.1, Y[4] + 0.16), 90, dist=0.08, color="accent")
    push(b, (1.14, Y[4] + 0.1), (0.9, Y[4] + 0.2), (0.66, Y[4] + 0.05))
    push(b, (0.6, Y[3] + 0.05), (0.35, Y[3] - 0.18), (0.6, Y[4] + 0.2))
    b.caption = "push down, cut"

    # panel 3: the two pieces, top as enolate
    d = cs[2]
    d.text((0.05, 2.45), "3", pos="left", size="small", color="accent")
    # top piece, carbons 1-3, enolate
    for n in (1, 2, 3):
        d.point((0.6, Y[n]), color="ink", r=1.2)
    d.segment((0.6, Y[1]), (0.6, Y[2]), color="ink", width=0.8)
    double_bond(d, (0.6, Y[2] - 0.03), (0.6, Y[3] + 0.03), color="accent", width=0.8)
    d.text((0.3, Y[1]), "P", pos="center", size="scriptsize", color="mutedtext")
    d.label((0.95, Y[2]), r"\mathrm{O}", pos="left", size="scriptsize", color="accent")
    d.label((1.18, Y[2] + 0.16), r"-", pos="center", size="scriptsize", color="accent")
    d.segment((0.68, Y[2]), (0.9, Y[2]), color="ink", width=0.7)
    d.text((0.9, 2.42), "enolate", pos="center", size="scriptsize", color="mutedtext")
    # bottom piece, carbons 4-6, aldehyde
    for n in (4, 5, 6):
        d.point((0.6, Y[n]), color="ink", r=1.2)
    d.segment((0.6, Y[4]), (0.6, Y[6]), color="ink", width=0.8)
    double_bond(d, (0.74, Y[4]), (0.98, Y[4]), color="ink", width=0.7)
    d.label((1.12, Y[4]), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    d.text((0.3, Y[6]), "P", pos="center", size="scriptsize", color="mutedtext")
    d.caption = "two pieces"

    # panel 4: a proton lands on carbon three
    e = cs[3]
    e.text((0.05, 2.45), "4", pos="left", size="small", color="accent")
    for n in (1, 2, 3):
        e.point((0.6, Y[n]), color="ink", r=1.2)
    e.segment((0.6, Y[1]), (0.6, Y[2]), color="ink", width=0.8)
    e.segment((0.6, Y[2]), (0.6, Y[3]), color="ink", width=0.8)
    double_bond(e, (0.74, Y[2]), (0.98, Y[2]), color="ink", width=0.7)
    e.label((1.12, Y[2]), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    e.label((0.95, Y[3]), r"\mathrm{H}", pos="left", size="scriptsize", color="accent")
    push(e, (1.1, Y[3] - 0.18), (0.85, Y[3] - 0.1), (0.66, Y[3]))
    e.text((0.3, Y[1]), "P", pos="center", size="scriptsize", color="mutedtext")
    e.caption = "take a proton"

    # panel 5: the two products side by side
    f = cs[4]
    f.text((0.05, 2.45), "5", pos="left", size="small", color="accent")
    # DHAP, left
    for n, yy in ((1, 1.9), (2, 1.55), (3, 1.2)):
        f.point((0.4, yy), color="ink", r=1.1)
    f.segment((0.4, 1.9), (0.4, 1.2), color="ink", width=0.8)
    double_bond(f, (0.52, 1.55), (0.74, 1.55), color="ink", width=0.7)
    f.label((0.86, 1.55), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    f.text((0.4, 0.85), "DHAP", pos="center", size="scriptsize", color="mutedtext")
    # G3P, right
    for n, yy in ((4, 1.9), (5, 1.55), (6, 1.2)):
        f.point((1.05, yy), color="ink", r=1.1)
    f.segment((1.05, 1.9), (1.05, 1.2), color="ink", width=0.8)
    double_bond(f, (1.17, 1.9), (1.39, 1.9), color="ink", width=0.7)
    f.label((1.51, 1.9), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    f.text((1.05, 0.85), "G3P", pos="center", size="scriptsize", color="mutedtext")
    f.caption = "two sugars"
