"""F2, Chapter 4, fig:water-vs-linear. Oxygen in water has four pairs of electrons: two shared with hydrogens and two
lone pairs. All four keep apart, so the two bonds are pushed down to a bent shape of 104.5 degrees. If oxygen had no
lone pairs the molecule would be straight."""

import math

from _f2_04 import w  # noqa: F401
from bhb.figlib import figure

HALF = math.radians(104.5) / 2


def water(c, cx, cy, bent=True):
    o = (cx, cy)
    if bent:
        h1 = (cx - math.sin(HALF), cy - math.cos(HALF))
        h2 = (cx + math.sin(HALF), cy - math.cos(HALF))
    else:
        h1 = (cx - 1.0, cy)
        h2 = (cx + 1.0, cy)
    c.circle(o, 0.30, fill="energy", color="ink", width=1.0)
    for h in (h1, h2):
        c.segment(o, h, color="ink", width=1.4)
        c.circle(h, 0.20, fill="light", color="ink", width=1.0)
    c.text(o, r"\mathrm{O}", pos="center", color="white")
    return o, h1, h2


@figure("f2-04-water-vs-linear", size=(w(0.95), 2.5),
        alt="Left, a water molecule drawn bent: a red oxygen with two lone pairs of electrons drawn as two lobes on"
            " top, and two bonds going down to white hydrogens, with the angle 104.5 degrees marked. The four pairs,"
            " two lone and two bonding, keep apart around the oxygen. Right, the same atoms forced into a straight"
            " line, greyed out and crossed, labelled not how water is.")
def water_vs_linear(c):
    o, h1, h2 = water(c, 0.0, 0.0, bent=True)
    # two lone pairs as lobes on top of the oxygen
    for a in (58, 122):
        t = math.radians(a)
        c.circle((o[0] + 0.42 * math.cos(t), o[1] + 0.42 * math.sin(t)), 0.11, fill="dna", color="dna", width=0.8)
    c.text((0.0, 0.95), "two lone pairs", pos="above")
    c.text((0.0, -1.5), r"bent, 104.5°", pos="below", math=False)
    c.text((0.0, -2.0), "four pairs keep apart", pos="below")
    # the imagined straight molecule, greyed and crossed
    ox, _, _ = water(c, 4.2, 0.0, bent=False)
    c.segment((ox[0] - 1.3, ox[1] - 1.0), (ox[0] + 1.3, ox[1] + 1.0), color="accent", width=1.6)
    c.text((4.2, -1.5), "not how water is", pos="below")
