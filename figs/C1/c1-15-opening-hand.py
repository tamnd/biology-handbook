"""C1, Chapter 15, fig:opening-hand. Three frames of a developing hand. Ordered death of the cells between the finger
rays frees the fingers. Our own schematic, drawn from the shape of the idea; it is not a photograph and not to scale."""

from _c1_kit import inches
from bhb.figlib import figure

from _c1_15 import DEATH, KEY, lead, limb, w


@figure("c1-15-opening-hand", size=(w(1), 2.15), alt="Three frames of a developing hand, left to right. In the first the hand is a flat paddle with no gaps, "
            "and a band of cells between the finger rays is marked in a dark colour. In the second the marked cells "
            "are gone and shallow notches open between the fingers. In the third the fingers stand free.")
def opening_hand(c):
    inches(c, w(1), 2.15)
    y, xs = 0.88, (0.92, 2.62, 4.32)
    for x, web, words in zip(xs, (0.97, 0.88, 0.0), ("a flat paddle", "the band is gone", "free fingers"), strict=True):
        first = web > 0.9
        limb(c, (x, y), 0.8, web, band=DEATH if first else None, rays=first)
        c.text((x, 0.13), words, pos="center")
    for a, b in ((1.68, 1.9), (3.38, 3.6)):
        c.arrow((a, 1.0), (b, 1.0), width=1.2)
    c.text((0.02, 1.95), "these cells die", pos="right", gap=0, color=KEY)
    lead(c, (0.72, 1.86), (0.78, 1.47))
