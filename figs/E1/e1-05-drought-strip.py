"""E1, Chapter 5, fig:e1-05-drought-strip. The drought of 1977 in four steps, as a drawing with ten made-up birds. The
panels match mech:e1-05-drought."""

from _e1_05 import CODE, fruit, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of the mechanism
BEFORE = (1, 2, 4, 2, 1)       # birds in five classes from thin to thick beak
ALIVE = (0, 0, 1, 1, 1)        # the birds of BEFORE that live through the drought
NEXT = (0, 1, 3, 4, 2)         # the ten birds of the next generation
SMALL = [(0.8, -2.0), (1.35, -2.35), (1.9, -1.95), (2.45, -2.4), (2.95, -2.0), (3.5, -2.4), (4.0, -1.95), (1.1, -2.75),
         (2.2, -2.8), (3.2, -2.8), (3.9, -2.75), (0.7, -2.45)]
LARGE = [(4.75, -2.6), (5.2, -1.95)]


def birds(c, counts, alive=None):
    """The birds in columns 1 to 5, the living ones first; a dead bird is a hollow dot with a cross. A triangle marks
    the average of the living birds."""
    alive = counts if alive is None else alive
    for k, n in enumerate(counts):
        x = k + 1
        for j in range(n):
            y = 0.5 + 0.88 * j
            if j < alive[k]:
                c.circle((x, y), 0.34, fill="ink", color="ink", width=0.7)
            else:
                c.circle((x, y), 0.34, fill="white", color="muted", width=0.8)
                for s in (-1, 1):
                    c.segment((x - 0.2, y - 0.2 * s), (x + 0.2, y + 0.2 * s), color="muted", width=0.8)
    c.segment((0.4, 0), (5.6, 0), color="ink", width=0.9)
    m = sum((k + 1) * n for k, n in enumerate(alive)) / sum(alive)
    c.polygon([(m, -0.08), (m - 0.24, -0.52), (m + 0.24, -0.52)], fill="accent", color="accent", width=0.4)
    c.text((1, -0.95), "\\strut thin", pos="center", size="footnotesize", color="mutedtext")
    c.text((5, -0.95), "\\strut thick", pos="center", size="footnotesize", color="mutedtext")


def seeds(c, small):
    for x, y in small:
        c.circle((x, y), 0.11, fill=tint("ink", 0.7), color="ink", width=0.5)
    for x, y in LARGE:
        fruit(c, x, y, r=0.23, width=0.5)


@figure("e1-05-drought-strip", size=(w(1), 2.45), panels=4, cols=4, aspect="equal",
        alt="Four panels from left to right. Panel a, before: ten dots for birds stand in a row of columns from thin to"
            " thick beak, and under them lie many small seeds and a few large ones. Panel b, the drought: the same ten"
            " birds, but the small seeds are almost gone and the large ones remain. Panel c, deaths: most dots on the"
            " thin side are hollow with a cross, and most of the filled dots stand on the thick side. Panel d, the next"
            " generation: ten filled dots again, now with more of them on the thick side, over many small and large"
            " seeds. A small triangle marks the average, which moves to the right from panel b to panel c.")
def drought_strip(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        p.view(0.2, 5.9, -3.1, 4.0)
    birds(p1, BEFORE)
    seeds(p1, SMALL)
    p1.caption = "before"
    birds(p2, BEFORE)
    seeds(p2, SMALL[1:2])
    p2.caption = "the drought"
    birds(p3, BEFORE, ALIVE)
    seeds(p3, SMALL[1:2])
    p3.caption = "deaths"
    birds(p4, NEXT)
    seeds(p4, SMALL)
    p4.caption = "next generation"
