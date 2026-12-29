"""E4, Chapter 11, fig:e4-11-dimetrodon (06-the-sail-of-dimetrodon.md). The largest and the smallest Dimetrodon at one scale.

Lengths from Canoville and co-workers (2026): 4.6 m for the largest from nose to tail; 55 cm without the tail for the small species of the
Bromacker quarry. Free tips of the spines after Rega and co-workers (2012). Height of the sail, skin and soft body are restored."""

from _e4_11 import CODE, dimetrodon, say, scale_bar, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import bodies

W, H = w(1), 2.32
K = 0.8                         # inches for one metre


@figure("e4-11-dimetrodon", size=(W, H), aspect="equal",
        alt="A large Dimetrodon from the side, facing left, 4.6 metres long, with a tall rounded sail held by thin spines, sprawling legs and a long tail. A person of 1.7 metres stands to its"
            " right, with the small species from Germany at the same scale, whose body without the tail is 55 centimetres long. The skin between the spines is pale with a dashed upper edge."
            " A bar shows 1 metre.")
def sail(c):
    c.view(0, W, 0, H)
    g = 0.42
    c.segment((0.03, g), (W - 0.03, g), color="muted", width=0.8)
    dimetrodon(c, 0.08, g + 0.02, K)
    bodies.person(c, at=(4.12, g + 0.02), level=2, long=1.7 * K)
    dimetrodon(c, 4.48, g + 0.01, K, long=0.55, tail=0.0, sail=0.27, width=0.45, spines=16)
    say(c, 2.05, 1.85, "largest species, 4.6 m", pos="right")
    say(c, 4.52, 1.52, ["smallest,", "55 cm", "without", "the tail"], pos="right")
    scale_bar(c, 0.12, 0.26, 1.0 * K, "1 m", above=False)
