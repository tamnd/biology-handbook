"""F2, Chapter 8, fig:chapter-map. The five stops of the chapter, with a branch to the home lab."""

from _f2_08 import CODE, w
from _f2_kit import box_map
from bhb.figlib import figure


@figure("f2-08-chapter-map", size=(w(1), 1.6),
        alt="A row of five numbered boxes joined left to right by arrows, each with a short title: the riddle of the"
            " willow, balancing the equation, counting with moles, when one runs out, and carbon into wood. A branch"
            " arrow drops from box four to a sixth box below, labelled home lab, baking soda and vinegar under a"
            " balloon.")
def chapter_map(c):
    box_map(c, [r"the riddle\\of the\\willow", r"balancing\\the\\equation", r"counting\\with\\moles",
                r"when one\\runs out", r"carbon\\into wood"], r"home lab: baking\\soda and vinegar", 4)
