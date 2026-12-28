"""F3, Chapter 4, fig:f3-04-opening-plate. A saturated chain with a block of solid, and a chain with one cis double bond
with a drop of oil."""

from _f3_04 import drop, ice
from _f3_kit import CODE, both, fatty, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-04-opening-plate", size=(5.29, 2.7),
        alt="Two fat molecules drawn as skeletal zigzags, one above the other, joined by a bracket that reads"
            " both are fat. The top chain is straight, labelled a saturated chain, with a block of ice beside it"
            " and the word solid. The bottom chain has a single bend halfway along, labelled a cis double bond,"
            " with a drop of oil beside it and the word liquid. A note reads one bend is the whole difference.")
def opening_plate(c):
    inch(c)
    m = fatty(c, (0.3, 0.55), 14, b=0.22)
    c.text((1.55, 0.95), "a saturated chain", pos="center")
    m = fatty(c, (0.3, -0.72), 16, 8, b=0.22, hi="C8=C9")
    c.text((1.75, -0.02), "a cis double bond", pos="center", color="accent")
    ice(c, (3.62, 0.62), 0.36)
    c.text((3.65, 0.36), "solid", pos="below")
    drop(c, (3.65, -0.6), 0.19)
    c.text((3.65, -0.83), "liquid", pos="below")
    c.polyline([(4.05, 0.62), (4.17, 0.62), (4.17, -0.5), (4.05, -0.5)], color="muted", width=1.0)
    lines(c, (4.25, 0.06), "both|are fat", pos="right", align="left", gap=0)
    c.text((2.3, -1.2), "one bend is the whole difference", pos="center", color="muted")
