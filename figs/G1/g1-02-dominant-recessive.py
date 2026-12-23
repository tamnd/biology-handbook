"""G1, Chapter 2, fig:dominant-recessive. Mendel's seed-shape cross over three generations: a round and a wrinkled

parent, an all-round first generation, and a second generation in which the wrinkled form returns in about one in four.
"""

from _g1_02 import CODE, seed, seed_plant, w  # noqa: F401
from bhb.figlib import figure, tint

DOM = tint("accent", 0.5)


def tray_seed(c, x, y, kind):
    seed(c, x, y, kind, r=0.16, fill=DOM if kind == "round" else "white")


@figure("g1-02-dominant-recessive", size=(w(0.9), 3.2), aspect="equal",
        alt="A breeding diagram in three rows joined by lines. The top row has two parent plants: on the left a plant"
            " bearing round seeds, on the right a plant bearing wrinkled seeds, with a cross sign between them. The"
            " middle row, the F1, is three plants, every one bearing round seeds; a note says the wrinkled form has"
            " vanished. The bottom row, the F2, is a tray of sixteen seeds, twelve round and four wrinkled, the round"
            " ones in the accent colour, with the counts 5474 round and 1850 wrinkled beside it.")
def dominant_recessive(c):
    top, mid, bot = 6.6, 4.3, 1.9
    # parents
    seed_plant(c, 2.4, top, kind="round", fill=DOM)
    seed_plant(c, 5.6, top, kind="wrinkled")
    c.text((4.0, top + 0.5), "x", pos="center", size="footnotesize", color="mutedtext")
    c.text((2.4, top - 0.2), "round", pos="below", size="footnotesize", color="mutedtext")
    c.text((5.6, top - 0.2), "wrinkled", pos="below", size="footnotesize", color="mutedtext")
    # F1, all round
    for x in (2.2, 4.0, 5.8):
        seed_plant(c, x, mid, kind="round", fill=DOM)
    c.text((7.4, mid + 0.6), "F1: all round", pos="right", size="footnotesize", color="mutedtext")
    # F2 tray
    kinds = ["round"] * 12 + ["wrinkled"] * 4
    k = 0
    for row in range(2):
        for col in range(8):
            tray_seed(c, 1.4 + 0.62 * col, bot + 0.4 - 0.62 * row, kinds[k])
            k += 1
    c.text((7.4, bot + 0.1), "5474 round", pos="right", size="footnotesize", color="mutedtext")
    c.text((7.4, bot - 0.4), "1850 wrinkled", pos="right", size="footnotesize", color="mutedtext")
    # connecting lines
    col, lw = "muted", 0.8
    c.segment((4.0, top + 0.1), (4.0, mid + 1.5), color=col, width=lw)
    c.segment((4.0, mid + 1.5), (4.0, mid + 1.3), color=col, width=lw)
    c.text((4.3, (top + mid) / 2 + 0.6), "self-cross", pos="right", size="footnotesize", color="mutedtext")
    c.segment((4.0, mid - 0.2), (4.0, bot + 1.3), color=col, width=lw)
