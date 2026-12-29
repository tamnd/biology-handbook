"""F5, Chapter 12, fig:f5-12-jackpot-trees. One mutation late and one early in a tree of dividing cells."""

from _f5_12 import CODE, flash, tree, w, words  # noqa: F401
from bhb.figlib import figure


@figure("f5-12-jackpot-trees", size=(w(1), 2.55), panels=2, cols=2, aspect="equal",
        alt="Two trees of dividing cells, each from one cell at the top to sixteen cells in the fifth row. Panel a, a late mutation: one cell in the last row is filled, and a star marks its birth. Panel b, an early mutation: a cell of the second row is filled, with a star beside it. All its daughters are filled, so eight of the sixteen cells in the last row are mutants.")
def jackpot_trees(a, b):
    for c, mutant, title, dx in ((a, (4, 10), "a late mutation", 0.13), (b, (1, 1), "an early mutation", 0.2)):
        c.view(0, 2.5, 0, 2.1)
        at = tree(c, 1.25, 1.98, 2.4, 0.42, 5, mutant)
        x, y = at[mutant[0]][mutant[1]]
        if mutant[0] == 4:
            flash(c, x, y - 0.16)
        else:
            flash(c, x + 0.17, y + 0.05)
        c.caption = title
