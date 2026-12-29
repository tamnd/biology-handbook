"""P1, Chapter 2, fig:p1-02-two-cells (01-a-limp-lettuce-leaf.md). A leaf cell and an animal cell, cut through the middle, at one scale. The unit is one micrometre.
The sizes are those of the drawing library: a leaf cell of Arabidopsis and an animal cell in culture."""

from _p1_02 import head, lead, say, w
from bhb.figlib import figure
from bhb.figlib.bio import cells

W, H = w(1), 2.95
U = 88.0


@figure("p1-02-two-cells", size=(W, H), aspect="equal",
        alt="Two cells cut open and drawn at one scale. On the left a large plant cell with a wall. A pale blue vacuole fills nearly all of it, and eleven green "
            "chloroplasts and the nucleus lie in the thin layer between the vacuole and the wall. On the right an animal cell, a third as wide, with a nucleus in "
            "the middle, small mitochondria round it and no wall. A bar shows 10 micrometres.")
def two_cells(c):
    c.view(0, U, 0, U * H / W)
    cells.plant_cell(c, (27, 21.5), 0, 2, seed=3, chloroplasts=11)
    cells.animal_cell(c, (71, 21.5), 0, 2, seed=2)
    head(c, 27, 46.3, "a cell of a leaf")
    head(c, 71, 46.3, "a cell of an animal")
    say(c, 27, 21.5, "vacuole")
    say(c, 55.5, 8.2, "wall", pos="right")
    lead(c, (55.3, 8.2), (48.8, 11.4))
    say(c, 55.5, 13.0, "chloroplast", pos="right")
    lead(c, (55.3, 13.0), (50.0, 17.9))
    say(c, 55.5, 38.2, "nucleus", pos="right")
    lead(c, (55.3, 38.2), (36.5, 34.8))
    lead(c, (63.2, 36.4), (68.0, 24.2))
    c.segment((72, 5.0), (82, 5.0), color="ink", width=2.2)
    say(c, 77, 2.0, r"10~\textmu m")
