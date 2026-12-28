"""F2, Chapter 7, fig:chapter-map. The five stops of the chapter, with a branch to the home lab."""

from _f2_07 import CODE, w
from _f2_kit import box_map
from bhb.figlib import figure


@figure("f2-07-chapter-map", size=(w(1), 1.6),
        alt="A row of five numbered boxes joined left to right by arrows, each with a short title: counting by"
            " weighing, molar mass, concentration, dilution, recipes for a solution. A branch arrow drops from box"
            " five to a sixth box below, labelled home lab, a drink of a known strength.")
def chapter_map(c):
    box_map(c, [r"counting\\by\\weighing", r"molar\\mass", "concen-\\\\tration", "dilution", r"recipes\\for a\\solution"],
            r"home lab: a drink of\\a known strength", 5)
