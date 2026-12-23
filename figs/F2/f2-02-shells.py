"""F2, Chapter 2, fig:shells. Three atoms with their electrons in shells, filled from the inside out. Sodium has one
electron alone in its outer shell, neon a full outer shell, and chlorine an outer shell one short of full. Not to
scale: the core is far smaller than drawn.
"""

from _f2_02 import CODE, shell_atom, w  # noqa: F401
from bhb.figlib import figure

ATOMS = [
    (1.3, "Na", [2, 8, 1], "2, 8, 1"),
    (4.2, "Ne", [2, 8], "2, 8"),
    (7.1, "Cl", [2, 8, 7], "2, 8, 7"),
]


@figure("f2-02-shells", size=(w(1), 3.0), aspect="equal",
        alt="Three atoms drawn as a small dark core with rings of dots around it. Sodium, labelled 2, 8, 1, has a full"
            " inner ring of two dots, a full second ring of eight, and a single dot on the third ring. Neon, labelled"
            " 2, 8, has two full rings and nothing outside. Chlorine, labelled 2, 8, 7, has a full inner ring, a full"
            " second ring, and a third ring with seven dots and one gap. The outer electrons are drawn larger.")
def shells(c):
    for cx, name, shells_, label in ATOMS:
        rmax = shell_atom(c, cx, 1.1, shells_, outer_color="accent")
        c.text((cx, 1.1 + rmax + 0.2), name, pos="above", size="small", math=False)
        c.text((cx, 1.1 - rmax - 0.2), label, pos="below", size="footnotesize", math=False)
