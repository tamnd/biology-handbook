"""F2, Chapter 2, fig:give-and-take. Sodium gives its one valence electron to chlorine. Sodium is left with a full
second shell and a positive charge; chlorine fills its outer shell and takes a negative charge; the opposite charges
pull the ions together into salt.
"""

from _f2_02 import CODE, shell_atom, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-02-give-and-take", size=(w(1), 3.4), aspect="equal",
        alt="On the left a sodium atom drawn as shells 2, 8, 1, with its single outer electron highlighted. An arrow"
            " carries that one electron to the right, to a chlorine atom drawn as shells 2, 8, 7, with one gap in its"
            " outer shell. Below, the results: a sodium ion labelled Na plus, now shells 2, 8 with a positive charge,"
            " and a chloride ion labelled Cl minus, now shells 2, 8, 8 with a negative charge. A bracket joins the two"
            " ions and labels them as held together in salt.")
def give_and_take(c):
    xl, xr, ytop, ybot = 1.2, 5.6, 3.4, 1.0
    # top row: the neutral atoms, sodium giving to chlorine
    r1 = shell_atom(c, xl, ytop, [2, 8, 1], outer_color="accent")
    c.text((xl, ytop + r1 + 0.18), "Na, 2, 8, 1", pos="above", size="footnotesize", math=False)
    r2 = shell_atom(c, xr, ytop, [2, 8, 7], outer_color="ink")
    c.text((xr, ytop + r2 + 0.18), "Cl, 2, 8, 7", pos="above", size="footnotesize", math=False)
    c.arrow((xl + r1 + 0.1, ytop), (xr - r2 - 0.1, ytop), color="accent", width=1.1)
    c.text(((xl + xr) / 2, ytop + 0.12), "one electron", pos="above", size="footnotesize", color="accent", math=False)

    # bottom row: the ions
    r3 = shell_atom(c, xl, ybot, [2, 8], outer_color="ink")
    c.text((xl, ybot - r3 - 0.18), "Na+ , 2, 8", pos="below", size="footnotesize", math=False)
    r4 = shell_atom(c, xr, ybot, [2, 8, 8], outer_color="ink")
    c.text((xr, ybot - r4 - 0.18), "Cl- , 2, 8, 8", pos="below", size="footnotesize", math=False)
    c.text((xl, ybot), "+", pos="center", size="small", color="accent", math=False)
    c.text((xr + r4 + 0.12, ybot), "-", pos="right", size="small", color="accent", math=False)
    # a brace joining the two ions
    c.brace((xr + r4 + 0.3, ybot - r4 - 0.5), (xl - r3 - 0.3, ybot - r4 - 0.5),
            label="held together in salt", math=False)
