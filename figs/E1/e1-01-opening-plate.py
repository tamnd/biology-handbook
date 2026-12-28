"""E1, Chapter 1, fig:e1-01-opening-plate. Two samples of two-spot ladybirds from one Dutch town, 1980 and 2004. Each
beetle of the drawing stands for 5 per cent of the sample (Brakefield and de Jong 2011, Table 1: 56.4 per cent of 3,995
and 24.3 per cent of 107 at Etten-Leur). Our own drawing."""

from _e1_01 import CODE, herd, w  # noqa: F401
from bhb.figlib import figure

BLACK_1980 = round(56.4 / 5)
BLACK_2004 = round(24.3 / 5)


@figure("e1-01-opening-plate", size=(w(1), 2.85), panels=2, cols=2,
        alt="Two panels, each with twenty two-spot ladybirds seen from above in four rows of five. Some are red with one"
            " black spot on each wing case, the others are black with red spots. In the left panel, for 1980, eleven of"
            " the twenty are black. In the right panel, for 2004, five of the twenty are black.")
def opening_plate(a, b):
    for p, n, cap in ((a, BLACK_1980, "1980: 11 of 20 are black"), (b, BLACK_2004, "2004: 5 of 20 are black")):
        herd(p, 0, 0, n, 20, 5, dx=1.12, dy=1.12, r=0.4)
        p.caption = cap
