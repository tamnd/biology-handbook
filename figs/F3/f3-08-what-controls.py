"""F3, Chapter 8, fig:what-controls. The four things that steer a substitution toward one path or the other."""

from _f3_08 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A table with four rows, one for each deciding factor, and two columns, favours one step and favours two"
       " steps. Row the carbon: one step, a methyl or a carbon with one neighbour, open and cannot hold a charge; two"
       " steps, a carbon with three neighbours, crowded and holds a charge well. Row the leaving group: one step, a"
       " good leaving group helps; two steps, a good leaving group is needed most. Row the nucleophile: one step, a"
       " strong nucleophile; two steps, a weak nucleophile. Row the solvent: one step, a solvent that frees the"
       " nucleophile; two steps, a solvent that steadies a charge, such as water. A heading reads what steers a"
       " substitution.")

ROWS = [
    ("the carbon", ["methyl or one neighbour,", "open, holds no charge"],
     ["three neighbours, crowded,", "holds a charge well"]),
    ("the leaving group", ["a good one helps"], ["a good one needed most"]),
    ("the nucleophile", ["a strong nucleophile"], ["a weak nucleophile"]),
    ("the solvent", ["frees the nucleophile"], ["steadies a charge, as water"]),
]

X_FACTOR, X_ONE, X_TWO = 1.3, 4.6, 7.9
TOP = 2.85


@figure("f3-08-what-controls", size=(w(1), 3.2), aspect="auto", alt=ALT)
def what_controls(c):
    c.text(((X_ONE + X_TWO) / 2, TOP + 0.2), "what steers a substitution", pos="center", size="footnotesize",
           color="ink")
    c.text((X_ONE, TOP - 0.18), "favours one step", pos="center", size="footnotesize", color="accent")
    c.text((X_TWO, TOP - 0.18), "favours two steps", pos="center", size="footnotesize", color="mutedtext")
    c.segment((0.4, TOP - 0.42), (9.3, TOP - 0.42), color="light", width=0.9)
    c.segment((2.55, 0.2), (2.55, TOP - 0.42), color="light", width=0.7)
    c.segment((6.25, 0.2), (6.25, TOP - 0.42), color="light", width=0.7)

    y = TOP - 0.75
    for name, one, two in ROWS:
        c.text((X_FACTOR, y), name, pos="center", size="footnotesize", color="ink")
        for j, line in enumerate(one):
            c.text((X_ONE, y + 0.1 - 0.24 * j), line, pos="center", size="scriptsize", color="ink")
        for j, line in enumerate(two):
            c.text((X_TWO, y + 0.1 - 0.24 * j), line, pos="center", size="scriptsize", color="ink")
        y -= 0.62
        c.segment((0.4, y + 0.22), (9.3, y + 0.22), color="light", width=0.4)
