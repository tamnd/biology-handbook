"""F2, Chapter 1, fig:chapter-map. The five stops of the chapter, with a branch to the data lab."""

from _f2_01 import CODE, w  # noqa: F401
from _f2_kit import box_map
from bhb.figlib import figure

STOPS = [r"what a\\body is\\made of", r"inside\\the atom", r"isotopes\\and mass", r"why these\\four",
         r"across\\scales"]


@figure("f2-01-chapter-map", size=(w(0.93), 1.9),
        alt="A row of five numbered boxes joined left to right by arrows, each with a short title: what a body is"
            " made of, inside the atom, isotopes and mass, why these four, across scales. A branch arrow drops from"
            " box four to a sixth box below, labelled data lab, the elements in food.")
def chapter_map(c):
    box_map(c, STOPS, r"data lab:\\elements in food", 4)
