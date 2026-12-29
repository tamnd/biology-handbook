"""F9, Chapter 10, fig:cells-steps. Four steps in the history of the HeLa cells and who decided at each [@beskow2016;
@hudson2013]. The number of seats at the table is ours; the two filled ones are the two members of the family.
"""

from _f9_10 import CODE, box, dish, w, words  # noqa: F401
from bhb.figlib import figure, tint

COL = 1.33


@figure("f9-10-cells-steps", size=(w(1), 2.45), aspect="equal",
        alt="Four panels in a row. (a) 1951, taken: a small round dish with dots; under it, who decided: a doctor. (b) "
            "After 1951, given away: one dish with arrows to three dishes; who decided: the laboratory. (c) March "
            "2013, genome online: a page with rows of letters; who decided: another laboratory. (d) August 2013, "
            "agreement: a table with six seats, two of them filled; who decided: the family and the institutes.")
def cells_steps(c):
    heads = (("(a) 1951", "taken"), ("(b) after 1951", "given away"), ("(c) March 2013", "genome online"),
             ("(d) August 2013", "agreement"))
    who = (("a doctor",), ("the laboratory",), ("another", "laboratory"), ("the family and", "the institutes"))
    for k in range(4):
        x = COL * k + 0.65
        box(c, x - 0.62, 0.0, x + 0.62, 2.45, color="muted", width=0.7)
        words(c, x, 2.29, heads[k], pos="center", step=0.18)
        c.segment((x - 0.5, 0.72), (x + 0.5, 0.72), color="muted", width=0.6)
        c.text((x, 0.59), "who decided:", pos="center", size="footnotesize", color="mutedtext")
        words(c, x, 0.39, who[k], pos="center", step=0.18)
    y = 1.38
    dish(c, 0.65, y, r=0.3)
    x = COL + 0.65
    dish(c, x - 0.35, y, r=0.17)
    for dy in (-0.42, 0.0, 0.42):
        c.arrow((x - 0.14, y + 0.35 * dy), (x + 0.2, y + 0.85 * dy), color="ink", width=0.9)
        dish(c, x + 0.38, y + dy, r=0.15)
    x = 2 * COL + 0.65
    box(c, x - 0.4, y - 0.48, x + 0.4, y + 0.48, width=1.0)
    for k, row in enumerate(("ACGTTA", "GGCATC", "TTAGCA", "CATGGA")):
        c.text((x, y + 0.31 - 0.205 * k), row, pos="center", size="footnotesize", color="mutedtext", math=False)
    x = 3 * COL + 0.65
    box(c, x - 0.38, y - 0.17, x + 0.38, y + 0.17, fill=tint("ink", 0.93), width=1.0)
    for i, dx in enumerate((-0.25, 0.0, 0.25)):
        for j, dy in enumerate((0.32, -0.32)):
            full = j == 0 and i < 2
            c.circle((x + dx, y + dy), 0.09, color="accent" if full else "ink", width=1.0,
                     fill="accent" if full else "white")
