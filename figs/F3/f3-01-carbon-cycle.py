"""F3, Chapter 1, fig:carbon-cycle. The carbon cycle, the largest scale of the carbon story.

Plants build carbon dioxide from the air into carbon frames; animals and decay return it to the air. Living things
hold about 550 Gt of carbon (baron2018). The same atoms travel the loop again and again.
"""

from _f3_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-01-carbon-cycle", size=(w(0.9), 2.9),
        alt="A loop diagram of the carbon cycle. At the top, a box for carbon dioxide in the air. An arrow down the"
            " left, labelled photosynthesis, leads to a box of living carbon frames drawn in the accent colour,"
            " labelled about 550 gigatonnes of carbon in living things. An arrow up the right, labelled respiration"
            " and burning, returns carbon dioxide to the air. A note says the same carbon atoms move around the"
            " loop again and again.")
def carbon_cycle(c):
    c.rounded_rect(-1.8, 1.9, 1.8, 2.9, 0.2, fill=tint("light", 0.6), color="ink", width=1.0)
    c.text((0.0, 2.4), "carbon dioxide in the air", pos="center", size="footnotesize")

    c.rounded_rect(-2.1, -0.9, 2.1, 0.4, 0.2, fill=tint("accent", 0.4), color="ink", width=1.0)
    c.text((0.0, 0.0), "living things", pos="center", size="footnotesize")
    c.text((0.0, -0.45), "about 550 Gt of carbon", pos="center", size="footnotesize")

    c.arrow((-2.0, 1.85), (-2.0, 0.45), width=1.0)
    c.text((-2.35, 1.15), "photosynthesis", pos="left", size="footnotesize")

    c.arrow((2.0, 0.45), (2.0, 1.85), width=1.0)
    c.text((2.35, 1.15), "respiration, burning", pos="right", size="footnotesize")

    c.text((0.0, -1.5), "the same atoms travel the loop again and again", pos="center", size="footnotesize")
