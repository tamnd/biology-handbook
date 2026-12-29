"""E4, Chapter 6, fig:e4-06-hand-and-dickinsonia (04-the-oval-in-the-sandstone.md). A large and a middle-sized Dickinsonia beside a hand.

The outline (a flat oval, a midline, narrow units that run from it to the rim and grow narrower to the back) follows the
descriptions and measurements of Evans, Droser and Gehling (2017) and Evans, Gehling, Erwin and Droser (2021). The lengths,
140 mm and 19 mm, are the largest and the middle one of the data set dickinsonia-size, the widths follow its line."""

from _e4_06 import CODE, SAND, dickinsonia, hand, lead, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5
CM = 0.155                      # one centimetre on the page, in inches


@figure("e4-06-hand-and-dickinsonia", size=(W, H), aspect="equal",
        alt="A slab of sandstone from above. On it lies the print of a flat oval body, 14 cm long and 12 cm wide, with a line down the middle and many narrow units that run from the line to"
            " the rim on both sides and grow narrower towards the back. Beside it lies a small one of about 2 cm. At the right lies an open human hand, a little longer than the large"
            " fossil. A bar shows 5 cm.")
def slab(c):
    c.view(0, W, 0, H)
    c.polygon([(0.06, 0.1), (0.02, 1.4), (0.1, 2.6), (0.05, H - 0.06), (2.2, H - 0.02), (W - 0.06, H - 0.08), (W - 0.02, 2.0), (W - 0.1, 0.9), (W - 0.03, 0.04), (2.6, 0.08)], fill=SAND, color="ink", width=0.8)
    s = 14.05 * CM
    dickinsonia(c, 1.55, 1.78, s, turn=0, n=38, wide=0.856, mark_last=None)
    dickinsonia(c, 3.03, 0.92, 1.92 * CM, turn=-20, n=14, wide=0.87, width=0.7, fine=0.3)
    hand(c, 4.2, 0.53, 18.5 * CM, turn=0)
    say(c, 1.55, 3.12, "front")
    say(c, 1.55, 0.5, "back")
    lead(c, (1.57, 2.3), (2.62, 2.95))
    say(c, 2.66, 2.98, "midline", pos="right")
    say(c, 3.03, 0.55, "2 cm")
    c.path([(0.25, 0.3), (0.25 + 5 * CM, 0.3)], color="ink", width=2.0)
    say(c, 0.25 + 5 * CM + 0.07, 0.3, "5 cm", pos="right")
