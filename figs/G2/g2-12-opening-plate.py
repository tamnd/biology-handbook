"""G2, Chapter 12, fig:g2-12-opening-plate. Three petunias: two of them carry an extra copy of the gene for violet."""

from _g2_12 import flower, inch, leaf, lines
from bhb.figlib import figure, tint

STEM = tint("plastid", 0.25)


@figure(
    "g2-12-opening-plate",
    size=(5.29, 3.3),
    alt=(
        "Three petunia plants side by side, each with one large flower of five lobes seen from the front. The left flower is violet, the "
        "middle one is white, and the right one is white with five violet bands, one along each lobe. The words below say: no added gene, "
        "one more gene, one more gene."
    ))
def opening_plate(c):
    inch(c)
    for k, (kind, words) in enumerate((("violet", "no added gene"), ("white", "one more gene|for violet"), ("star", "one more gene|for violet"))):
        x = 0.88 + 1.76 * k
        s = (-1) ** k
        c.spline([(x, 2.4), (x + 0.03 * s, 1.5), (x - 0.04 * s, 0.95), (x, 0.45)], color=STEM, width=3.2)
        leaf(c, (x - 0.02 * s, 0.98), 90 - 62 * s, 0.72, 0.5)
        leaf(c, (x + 0.0 * s, 0.68), 90 + 66 * s, 0.76, 0.5)
        leaf(c, (x, 1.3), 90 + 55 * s, 0.42, 0.5)
        flower(c, x, 2.4, 0.83, kind)
        lines(c, (x, 0.36), words, pos="below", gap=2)
