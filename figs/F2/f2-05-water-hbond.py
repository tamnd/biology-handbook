"""F2, Chapter 5, fig:water-hbond. A hydrogen bond between two water molecules: a hydrogen of the left molecule
points at a lone pair on the oxygen of the right molecule, joined by a dotted line. The O-O distance is about 0.28 nm."""

from _f2_05 import CODE, w, water_molecule
from bhb.figlib import figure


@figure("f2-05-water-hbond", size=(w(0.7), 2.2),
        alt="Two water molecules. Each is a bent shape with one oxygen in the middle and two hydrogens. The oxygen"
            " carries a small minus mark, each hydrogen a small plus mark. A hydrogen of the left molecule points"
            " straight at the oxygen of the right molecule, joined by a dotted line. The dotted line is labelled as"
            " the hydrogen bond, with the distance between the two oxygen atoms marked as about 0.28 nanometres.")
def water_hbond(c):
    # in inches: 1.8 for the 0.28 nm between the oxygens, so 0.62 for the 0.096 nm from oxygen to hydrogen
    r, far = 0.26, 1.8
    donor, _ = water_molecule(c, (0, 0), r=r, angle=-52, long=0.62 / r, minus=140)
    water_molecule(c, (far, 0), r=r, angle=0, long=0.62 / r, minus=130)
    c.segment((donor[0] + 0.2, 0), (far - 0.3, 0), color="accent", width=1.8, dash="dotted")
    c.text((1.17, -0.14), "hydrogen bond", pos="below", color="accent")
    # the distance between the two oxygens
    for x in (0, far):
        c.segment((x, 0.3), (x, 0.72), color="muted", width=0.6)
    c.path([(0, 0.66), (far, 0.66)], color="muted", width=0.9, arrow="<->")
    c.text((far / 2, 0.68), "\u2248 0.28 nm", pos="above", gap=1)
    c.text((0, -0.85), "donor", pos="below")
    c.text((far + 0.1, -0.85), "acceptor", pos="below")
