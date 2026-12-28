"""F3, Chapter 5, fig:f3-05-opening-plate. The two mirror forms of carvone: R smells of spearmint, S of caraway."""

from _f3_05 import carvone, centre, mirror
from _f3_kit import CODE, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-05-opening-plate", size=(5.29, 2.9),
        alt="Two skeletal drawings of carvone, one on each side of a vertical dashed line marked mirror. Each is"
            " a six-membered ring with a double bond, a carbon-oxygen double bond at the top, a methyl group, and"
            " a branched group hanging below on a solid wedge. The right drawing is the left drawing flipped left"
            " to right, so the wedge group points the other way. A red dot marks the one carbon where the two"
            " differ, the stereocentre. Under the left drawing the word spearmint, under the right the word"
            " caraway.")
def opening_plate(c):
    inch(c)
    for x, flip, words in ((1.2, False, "spearmint"), (3.95, True, "caraway")):
        m = carvone(c, (x, 0), flip, b=0.42, width=1.2)
        centre(m, "C5", r=3.2)
        c.text((x, -1.12), words, pos="center", color="accent")
    mirror(c, 2.575, -1.0, 0.95)
