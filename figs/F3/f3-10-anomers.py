"""F3, Chapter 10, fig:f3-10-anomers. The alpha and the beta form of glucose differ at carbon one, and trade through
the open chain."""

from _f3_10 import sugar
from _f3_kit import CODE, both, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-10-anomers",
    size=(4.75, 2.5),
    alt="Two six-membered sugar rings drawn side by side, each with the ring oxygen at the top right and"
    " carbon one to its right. On the left ring the new O H on carbon one points down below the ring,"
    " labelled alpha. On the right ring the new O H on carbon one points up above the ring, labelled beta."
    " A double reaction arrow joins the two through a small drawing of the open-chain carbonyl in the"
    " middle, labelled open chain. A note reads the two anomers differ only at carbon one, the anomeric"
    " carbon, and they trade through the open carbonyl; this trade is mutarotation.")
def draw_anomers(c):
    inch(c)
    m = sugar(c, (0.6, 0), one="down", hi="O1 C1-O1")
    c.text(m["C1"] + (0.1, 0.07), "1", pos="center", color="accent")
    c.text((0.6, -0.85), "alpha", pos="center", color="accent")
    both(c, 1.2, 1.55, 0)
    m = sugar(c, (2.2, 0), one="open", hi="O1 C1=O1")
    c.text(m["C1"] + (0.03, 0.14), "1", pos="center", color="accent")
    c.text((2.2, -0.85), "open chain", pos="center")
    both(c, 3.05, 3.4, 0)
    m = sugar(c, (4.05, 0), one="up", hi="O1 C1-O1")
    c.text(m["C1"] + (0.1, -0.07), "1", pos="center", color="accent")
    c.text((4.05, -0.85), "beta", pos="center", color="accent")
    lines(
        c,
        (2.3, -1.03),
        "the two anomers differ only at carbon one, the anomeric carbon;|the trade through the open chain is mutarotation",
        pos="below",
        gap=0,
        color="muted",
    )
