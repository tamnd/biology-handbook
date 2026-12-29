"""L1, Chapter 7, fig:l1-07-budmoth-cycle (07-a-moth-every-nine-years.md). One round of the larch budmoth and its wasps,
one panel for each step of mech:l1-07-budmoth. Our own drawing, not to scale."""

from _l1_07 import BROWN, CODE, GREEN, caterpillar, larch, w, wasp  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:l1-07-budmoth

WASPS = [(1.6, 4.55), (5.0, 4.75), (8.5, 4.6), (3.3, 4.45), (6.8, 4.5), (2.4, 0.35), (5.4, 0.25), (8.0, 0.4)]
WORMS = [(4.45, 2.68, 0), (7.25, 2.65, 0), (1.66, 2.70, 0), (3.72, 3.18, 48), (3.04, 2.09, 180), (5.85, 2.11, 180), (8.55, 2.13, 180), (6.52, 3.16, 48)]


def stage(p, worms, wasps, needles, colour, long=1.0):
    p.view(0, 10, -0.2, 5.3)
    larch(p, 5.0, 2.4, 7.3, needles=needles, colour=colour, width=0.8, tufts=6, long=long)
    for x, y, a in WORMS[:worms]:
        caterpillar(p, x, y, 1.25, angle=a)
    for k, (x, y) in enumerate(WASPS[:wasps]):
        wasp(p, x, y, 0.95, mirror=k % 2 == 1)


@figure("l1-07-budmoth-cycle", size=(w(1), 3.5), panels=4, cols=2,
        alt="Four panels, each with a larch branch. Panel a, few of both: a green branch, two caterpillars and one wasp. Panel b, needles"
            " eaten: a brown branch, eight caterpillars and three wasps. Panel c, wasps catch up: a branch with few needles, four"
            " caterpillars and eight wasps. Panel d, both are rare: a branch with green needles, one caterpillar and two wasps.")
def cycle(p1, p2, p3, p4):
    stage(p1, 2, 1, 1.0, GREEN)
    stage(p2, 8, 3, 0.7, BROWN, long=0.7)
    stage(p3, 4, 8, 0.45, GREEN)
    stage(p4, 1, 2, 0.9, GREEN)
    p1.caption = "few of both"
    p2.caption = "needles eaten"
    p3.caption = "wasps catch up"
    p4.caption = "both are rare"
