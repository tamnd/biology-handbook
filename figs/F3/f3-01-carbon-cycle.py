"""F3, Chapter 1, fig:f3-01-carbon-cycle. The loop of carbon between the air and living things.

The mass of carbon in living things, about 550 Gt, is from baron2018.
"""

from _f3_01 import glucose_ring, zigzag
from _f3_kit import CODE, Mol, card, go, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-01-carbon-cycle", size=(4.75, 2.6),
        alt="A loop diagram of the carbon cycle. At the top, a pool of carbon dioxide in the air. An arrow down"
            " the left, labelled photosynthesis, leads to a box of living carbon frames, sugars and other"
            " molecules, drawn in the accent colour and labelled about 550 gigatonnes of carbon in living things."
            " An arrow up the right, labelled respiration and burning, returns carbon dioxide to the air. A"
            " caption notes that the same carbon atoms move around the loop again and again.")
def carbon_cycle(c):
    inch(c)
    card(c, 1.2, 0.72, 3.5, 1.25, fill=tint("water", 0.85), color="water")
    c.label((2.35, 0.98), r"\mathrm{CO_2}\text{ in the air}", pos="center")
    card(c, 0.95, -1.15, 3.75, -0.2, fill=tint("accent", 0.86), color="accent")
    glucose_ring(c, (1.33, -0.52), 0.17)
    zigzag(c, (1.9, -0.52), 8, 0.17, color="accent")
    Mol(c, (3.32, -0.55), "C2 0,0; C1 C2 30; O1 C1 90 =; N C2 90; C3 C2 210; O2 C1 -30", b=0.17, base="accent")
    lines(c, (2.35, -0.72), "about 550 Gt of carbon|in living things", pos="below", gap=0)
    c.spline([(1.1, 0.98), (0.62, 0.7), (0.5, 0.2), (0.6, -0.35), (0.88, -0.65)], color="ink", width=1.3, arrow="->")
    c.spline([(3.82, -0.65), (4.1, -0.35), (4.2, 0.2), (4.08, 0.7), (3.6, 0.98)], color="ink", width=1.3, arrow="->")
    lines(c, (0.6, 0.25), "photosynthesis", pos="right")
    lines(c, (4.1, 0.25), "respiration|and burning", pos="left", align="right")
    c.text((2.35, -1.22), "the same carbon atoms go round again and again", pos="below", color="muted")
