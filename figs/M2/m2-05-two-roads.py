"""M2, Chapter 5, fig:m2-05-two-roads. The milestone figure: from pyruvate to lactate, and to ethanol with its gas."""

from _m2_05 import ENZ, GAS, carbons, chain, glow, inch, lines, square
from bhb.figlib import figure

PYRUVATE = "C1 0,0; C2 C1 30; O2:O C2 90 =; C3 C2 -30; O3:O C3 30 =; O4:O- C3 -90"
LACTATE = "C1 0,0; C2 C1 30; O2:OH C2 90; H2:H C2 -90 - 0.86; C3 C2 -30; O3:O C3 30 =; O4:O- C3 -90"
ALDEHYDE = "C1 0,0; C2 C1 30; O2:O C2 90 =; H2:H C2 -30 - 0.86"
ETHANOL = "C1 0,0; C2 C1 30; O2:OH C2 90; H2:H C2 -30 - 0.86; H3:H C2 -90 - 0.86"


def swap(c, p, q, bend, full, empty, away):
    """NADH comes to an arrow and leaves as NAD+: a bow from the point `full` over the arrow to the point `empty`."""
    c.spline([p, bend, q], color="ink", width=1.0, arrow="->")
    square(c, full, True, r=0.06, word=away)
    square(c, empty, False, r=0.06, word=away)


@figure("m2-05-two-roads", size=(5.30, 3.58),
        alt="At the top a row of six carbon atoms numbered 1 to 6, glucose; the discs 3 and 4 are rust red. An arrow"
            " leads down to pyruvate with the carbons 1, 2 and 3. To the left the lactate road: NADH becomes NAD plus,"
            " and lactate keeps carbons 1, 2 and 3. To the right the ethanol road in two steps: carbon 3 leaves as"
            " carbon dioxide and acetaldehyde keeps carbons 1 and 2; then NADH becomes NAD plus and ethanol is made."
            " The hydrogens that came from NADH lie on a pale blue ground. Below stand the sums: two lactate and two"
            " protons, or two ethanol and two carbon dioxide.")
def draw(c):
    inch(c)
    # glucose and pyruvate
    chain(c, (2.125, 3.42), (1, 2, 3, 4, 5, 6))
    lines(c, (1.98, 3.42), "glucose", pos="left", gap=0)
    c.arrow((2.65, 3.28), (2.65, 2.98), color="ink", width=1.2)
    lines(c, (2.75, 3.13), "glycolysis, two halves", pos="right", gap=0)
    carbons(c, (2.36, 2.36), PYRUVATE, (1, 2, 3))
    lines(c, (2.30, 2.70), "pyruvate", pos="left", gap=0)
    # to lactate
    c.path([(2.12, 2.18), (1.20, 1.56)], color="ink", width=1.5, arrow="<->")
    lines(c, (1.42, 2.02), "lactate|dehydrogenase", pos="left", align="right", color=ENZ, gap=0)
    swap(c, (2.20, 1.58), (1.70, 1.30), (1.76, 1.80), (2.28, 1.54), (1.76, 1.22), "right")
    m = carbons(c, (0.52, 1.02), LACTATE, (1, 2, 3))
    glow(c, m["H2"])
    lines(c, (0.42, 1.30), "lactate", pos="above", gap=0)
    # to ethanol
    c.arrow((3.28, 2.20), (3.94, 1.98), color="ink", width=1.5)
    lines(c, (3.62, 1.99), "pyruvate|decarboxylase", pos="below", color=ENZ, gap=0)
    c.spline([(3.62, 2.10), (3.86, 2.22), (4.00, 2.52)], color=GAS, width=1.2, arrow="->")
    carbons(c, (4.14, 2.74), "C3 0,0; O1:O C3 0 =; O2:O C3 180 =", (3,), centre="C3=O1 C3=O2")
    lines(c, (4.62, 2.74), "the gas|of the dough", pos="right", align="left", gap=0, color=GAS)
    m = carbons(c, (4.20, 1.80), ALDEHYDE, (1, 2))
    lines(c, (5.30, 2.18), "acetaldehyde", pos="left", gap=0)
    c.path([(4.42, 1.64), (4.42, 1.10)], color="ink", width=1.5, arrow="<->")
    lines(c, (4.34, 1.34), "alcohol|dehydrogenase", pos="left", align="right", color=ENZ, gap=0)
    swap(c, (4.80, 1.56), (4.80, 1.18), (4.47, 1.37), (4.88, 1.56), (4.88, 1.18), "right")
    m = carbons(c, (4.20, 0.47), ETHANOL, (1, 2))
    glow(c, m["H3"])
    lines(c, (4.08, 0.56), "ethanol", pos="left", gap=0)
    # the sums
    c.label((0.86, 0.0), r"\text{glucose}\rightarrow 2\,\text{lactate}+2\,\mathrm{H^+}", pos="center")
    c.label((3.98, 0.00), r"\text{glucose}\rightarrow 2\,\text{ethanol}+2\,\mathrm{CO_2}", pos="center")
