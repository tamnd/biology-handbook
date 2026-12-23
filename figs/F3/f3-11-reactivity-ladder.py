"""F3, Chapter 11, fig:reactivity-ladder. The ladder of acyl donors, downhill."""

from _f3_11 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A vertical ladder of five rungs, most reactive at the top, least reactive at the bottom. Top rung, acyl"
       " chloride R-CO-Cl, marked flask only, most reactive. Next, acid anhydride R-CO-O-CO-R. Next, thioester"
       " R-CO-S-R, marked the cell's carrier, with a star. Next, ester R-CO-O-R. Bottom rung, amide R-CO-N, marked"
       " most stable, holds a protein together. A downward arrow on the left runs from the top rung to the bottom,"
       " marked easier to donate; an upward arrow on the right runs from bottom to top, marked needs energy. A note"
       " reads acyl transfer runs downhill: a higher rung can acylate a lower one.")

RUNGS = [
    (5.0, r"\mathrm{R{-}CO{-}Cl}", "acyl chloride", "flask only, most reactive"),
    (4.1, r"\mathrm{R{-}CO{-}O{-}CO{-}R}", "acid anhydride", ""),
    (3.2, r"\mathrm{R{-}CO{-}S{-}R}", "thioester", "the cell's carrier"),
    (2.3, r"\mathrm{R{-}CO{-}O{-}R}", "ester", ""),
    (1.4, r"\mathrm{R{-}CO{-}N}", "amide", "most stable, holds a protein together"),
]


@figure("f3-11-reactivity-ladder", size=(w(0.9), 3.4), aspect="auto", alt=ALT)
def reactivity_ladder(c):
    xl, xr = 2.2, 6.0
    for y, formula, name, note in RUNGS:
        c.segment((xl, y), (xr, y), color="ink", width=0.9)
        c.label(((xl + xr) / 2, y + 0.24), formula, pos="center", size="scriptsize", color="ink")
        c.text((xl + 0.04, y + 0.22), name, pos="right", size="footnotesize", color="accent")
        if note:
            c.text((xr - 0.04, y - 0.04), note, pos="left", size="scriptsize", color="mutedtext")
    # star on the thioester rung
    c.text((xl - 0.22, 3.2), "*", pos="center", size="small", color="accent")
    # downward arrow on the left, easier to donate
    c.arrow((1.5, 5.0), (1.5, 1.4), color="accent", width=1.0)
    c.text((1.5, 5.25), "easier to donate", pos="center", size="scriptsize", color="accent")
    # upward arrow on the right, needs energy
    c.arrow((6.7, 1.4), (6.7, 5.0), color="muted", width=1.0)
    c.text((6.7, 1.15), "needs energy", pos="center", size="scriptsize", color="mutedtext")

    c.text((4.0, 0.6), "acyl transfer runs downhill: a higher rung can acylate a lower one", pos="center",
           size="footnotesize", color="ink")
