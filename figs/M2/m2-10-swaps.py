"""M2, Chapter 10, fig:m2-10-swaps. Three sugars of five carbons become two of six and one of three, in three moves."""

import math

from _m2_10 import SUGAR, inch, lines, pile
from bhb.figlib import figure

PANELS = 3
COLUMNS = (((5, 2), (5, 0), (5, 0)), ((3, 0), (7, 3), (5, 0)), ((6, 0), (4, 0), (5, 2)), ((6, 0), (6, 0), (3, 0)))
MOVES = ((0, 1), (1, 0), (2, 1))  # from which pile to which


@figure("m2-10-swaps", size=(5.29, 2.75),
        alt="Stacks of counters in four columns. First column: three stacks of five. Two counters go from one stack to the"
            " next. Second column: stacks of three, seven and five. Three counters go from the stack of seven to the stack of"
            " three. Third column: stacks of six, four and five. Two counters go from the stack of five to the stack of"
            " four. Last column: stacks of six, six and three.")
def draw(c):
    inch(c)
    pitch, step = 1.44, 0.27
    for i, column in enumerate(COLUMNS):
        tops = [pile(c, i * pitch + j * step, 0.0, n, dark, r=0.09, step=0.19) for j, (n, dark) in enumerate(column)]
        if i < 3:
            a, b = MOVES[i]
            y = max(t[1] for t in tops) + 0.40
            p, q = tops[a] + (0, 0.27), tops[b] + (0, 0.27)
            side = 1 if q[0] > p[0] else -1
            over = [(p[0] + side * 0.135 * (1 - math.cos(t)), y + 0.10 * math.sin(t)) for t in (math.pi * k / 16 for k in range(17))]
            c.path([p, *over, q], color=SUGAR, width=1.4, arrow="->")
            x = i * pitch + 2 * step
            c.arrow((x + 0.17, 0.55), (x + pitch - 2 * step - 0.17, 0.55), color="ink", width=1.3)
            c.label((x + (pitch - 2 * step) / 2, 0.70), str(i + 1), pos="center")
            lines(c, (x + (pitch - 2 * step) / 2, -0.36), ("transketolase|moves two", "transaldolase|moves three", "transketolase|moves two")[i])
