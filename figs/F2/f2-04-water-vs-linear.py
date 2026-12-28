"""F2, Chapter 4, fig:water-vs-linear. Oxygen in water has four pairs of electrons: two shared with hydrogens and two
lone pairs. All four keep apart, so the two bonds are pushed down to a bent shape of 104.5 degrees. If oxygen had no
lone pairs the molecule would be straight."""

import math

from _f2_04 import w
from bhb.figlib import figure, tint

HALF = math.radians(104.5) / 2


def water(c, o, ends, color, letter):
    for h in ends:
        c.segment(o, h, color="ink", width=1.4)
        c.circle(h, 0.13, fill="light", color="ink", width=1.0)
    c.circle(o, 0.2, fill=color, color="ink", width=1.0)
    if letter:
        c.text(o, r"\mathrm{O}", math=True, color=letter)


@figure("f2-04-water-vs-linear", size=(w(0.95), 2.0),
        alt="Left, a water molecule drawn bent: a red oxygen with two lone pairs of electrons drawn as two lobes on"
            " top, and two bonds going down to white hydrogens, with the angle 104.5 degrees marked. The four pairs,"
            " two lone and two bonding, keep apart around the oxygen. Right, the same atoms forced into a straight"
            " line, greyed out and crossed, labelled not how water is.")
def water_vs_linear(c):
    o = (0.9, 0.0)
    for a in (55, 125):                    # two lone pairs as lobes on top of the oxygen
        t = math.radians(a)
        c.circle((o[0] + 0.24 * math.cos(t), o[1] + 0.24 * math.sin(t)), 0.1, fill="dna", color="dna", width=0.8)
    water(c, o, [(o[0] + s * 0.66 * math.sin(HALF), -0.66 * math.cos(HALF)) for s in (-1, 1)], "energy", "white")
    c.text((0.9, 0.38), "two lone pairs", pos="above")
    c.text((0.9, -0.68), "bent, 104.5°", pos="below")
    c.text((0.9, -0.88), "four pairs keep apart", pos="below")
    # the straight molecule that water is not, in grey and crossed out
    x = 3.5
    water(c, (x, 0.0), [(x - 0.66, 0.0), (x + 0.66, 0.0)], tint("ink", 0.5), None)
    c.segment((x - 0.75, -0.45), (x + 0.75, 0.45), color="accent", width=1.6)
    c.segment((x - 0.75, 0.45), (x + 0.75, -0.45), color="accent", width=1.6)
    c.text((x, -0.68), "not how water is", pos="below")
