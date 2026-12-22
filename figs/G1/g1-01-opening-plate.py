"""G1, Chapter 1, fig:opening-plate. Darwin's snapdragons over three generations: a common and a peloric parent, an

all-common first generation, and a second generation in which the peloric star returns in about one plant in four.
"""

from _g1_01 import CODE, common_flower, peloric_flower, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-01-opening-plate", size=(w(1), 2.7), aspect="equal",
        alt="Three rows of snapdragon flowers, joined by lines that run from parents down to offspring. The top row"
            " has two parents: on the left a common snapdragon, a flower with a left and a right half that mirror each"
            " other; on the right a peloric snapdragon, a star-shaped flower with five equal petals round a centre."
            " The middle row is their offspring, five flowers, every one of the common mirror-image kind. The bottom"
            " row is the next generation, eight flowers: six of the common kind and two of the star-shaped peloric"
            " kind, which has come back. The two returned peloric flowers are drawn in the accent colour.")
def opening_plate(c):
    top, mid, bot = 5.4, 3.2, 1.0
    # parents
    common_flower(c, 4.0, top, s=0.34)
    peloric_flower(c, 8.0, top, s=0.34)
    c.text((6.0, top), "x", pos="center", size="footnotesize", color="mutedtext")
    # first generation, five common flowers
    f1 = [2.3, 4.15, 6.0, 7.85, 9.7]
    for x in f1:
        common_flower(c, x, mid, s=0.3)
    # second generation, eight flowers; the peloric ones at index 2 and 5 are in the accent colour
    f2 = [1.1, 2.6, 4.1, 5.6, 7.1, 8.6, 10.1, 11.6]
    peloric_idx = {2, 5}
    for i, x in enumerate(f2):
        if i in peloric_idx:
            peloric_flower(c, x, bot, s=0.28, colour="accent", filled=True)
        else:
            common_flower(c, x, bot, s=0.28)
    # the connecting lines, light so the flowers stand out
    lw, col = 0.8, "muted"
    c.segment((4.0, top - 0.5), (4.0, top - 0.9), color=col, width=lw)
    c.segment((8.0, top - 0.5), (8.0, top - 0.9), color=col, width=lw)
    c.segment((4.0, top - 0.9), (8.0, top - 0.9), color=col, width=lw)
    c.segment((6.0, top - 0.9), (6.0, mid + 0.75), color=col, width=lw)
    c.segment((f1[0], mid + 0.75), (f1[-1], mid + 0.75), color=col, width=lw)
    for x in f1:
        c.segment((x, mid + 0.75), (x, mid + 0.5), color=col, width=lw)
    c.segment((6.0, mid - 0.55), (6.0, bot + 0.7), color=col, width=lw)
    c.segment((f2[0], bot + 0.7), (f2[-1], bot + 0.7), color=col, width=lw)
    for x in f2:
        c.segment((x, bot + 0.7), (x, bot + 0.45), color=col, width=lw)
