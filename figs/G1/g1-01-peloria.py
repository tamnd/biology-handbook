"""G1, Chapter 1, fig:peloria. Darwin's snapdragon cross in three levels: a common and a peloric parent, an all-common

first generation, and a second generation in which the peloric star returns in about one plant in four. Darwin's
counts: 88 common, 2 intermediate, 37 peloric, out of 127 [@darwin1868].
"""

from _g1_01 import CODE, common_flower, peloric_flower, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-01-peloria", size=(w(0.9), 3.0), aspect="equal",
        alt="A breeding diagram in three levels. At the top, two parent flowers joined by a cross sign: on the left a"
            " common snapdragon with a mirrored left and right half, on the right a peloric snapdragon shaped like a"
            " five-pointed star. An arrow leads down to the middle level, which shows the first generation as three"
            " flowers, all of the common mirrored kind, with a note that the star shape has vanished. A second arrow,"
            " marked self-cross, leads down to the bottom level, which shows the second generation as a block of small"
            " flower icons: most are the common kind and about a quarter are the star-shaped peloric kind, drawn in"
            " the accent colour. Counts are printed beside the block: 88 common, 2 intermediate, 37 peloric, out"
            " of 127.")
def peloria(c):
    # parents
    common_flower(c, 3.3, 6.3, s=0.32)
    peloric_flower(c, 7.3, 6.3, s=0.32)
    c.text((5.3, 6.3), "x", pos="center", size="footnotesize", color="mutedtext")
    c.segment((3.3, 5.8), (5.3, 5.8), color="muted", width=0.9)
    c.segment((7.3, 5.8), (5.3, 5.8), color="muted", width=0.9)
    c.arrow((5.3, 5.8), (5.3, 5.1), color="muted", width=1.0)
    # first generation, all common
    for x in (3.6, 5.3, 7.0):
        common_flower(c, x, 4.6, s=0.28)
    c.text((5.3, 3.75), "the star shape has vanished", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((5.3, 3.4), (5.3, 2.7), color="muted", width=1.0)
    c.text((5.5, 3.05), "self-cross", pos="right", size="footnotesize", color="mutedtext")
    # second generation, a block of 24 flowers, six of them peloric (a quarter)
    cols = [1.6, 2.35, 3.1, 3.85, 4.6, 5.35, 6.1, 6.85]
    rows = [2.0, 1.25, 0.5]
    peloric = {(1, 0), (5, 0), (3, 1), (7, 1), (2, 2), (6, 2)}
    for r, y in enumerate(rows):
        for col, x in enumerate(cols):
            if (col, r) in peloric:
                peloric_flower(c, x, y, s=0.2, colour="accent", filled=True)
            else:
                common_flower(c, x, y, s=0.2)
    # Darwin's counts
    for k, line in enumerate(["88 common", "2 intermediate", "37 peloric", "out of 127"]):
        col = "accent" if line == "37 peloric" else "ink"
        c.text((8.0, 1.85 - 0.5 * k), line, pos="right", size="footnotesize", color=col)
