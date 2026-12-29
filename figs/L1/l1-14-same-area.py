"""L1, Chapter 14, fig:l1-14-same-area. The same 40 hectares of forest in one piece and in four pieces, to one scale. The numbers of species are made up."""

from _l1_14 import CODE, bar, square, w, words  # noqa: F401
from bhb.figlib import figure

REACH, ONE, FOUR, GAP = 100.0, 4e5 ** 0.5, 1e5 ** 0.5, 150.0


@figure("l1-14-same-area", size=(w(0.95), 3.0), panels=2, aspect="equal",
        alt="Two panels with the same total area of forest. Panel a shows one large square of 40 hectares with a "
            "pale rim and a large dark core, and the words 40 species below it. Panel b shows four small squares "
            "of 10 hectares each with a pale rim and a tiny dark core, each with the number 15, and the words 45 "
            "species together below them. A scale bar of 500 metres stands below.")
def same_area(a, b):
    total = 2 * FOUR + GAP
    square(a, 0, 0, ONE, REACH)
    words(a, ONE / 2, -40, "40 species", pos="below")
    bar(a, 0, -330, 500, "500 m")
    a.caption = "one piece"
    for x in (0, FOUR + GAP):
        for y in (0, FOUR + GAP):
            square(b, x, y, FOUR, REACH)
            words(b, x + FOUR / 2, y + FOUR - REACH / 2, "15")
    words(b, total / 2, -40, "45 species together", pos="below")
    b.caption = "four pieces"
