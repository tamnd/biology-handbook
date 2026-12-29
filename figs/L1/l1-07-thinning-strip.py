"""L1, Chapter 7, fig:l1-07-thinning-strip (02-a-crowd-of-sunflowers.md). Self-thinning in four steps, one panel for each
step of mech:l1-07-thinning. Our own drawing with twelve plants."""

from _l1_07 import BROWN, CODE, shoot, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:l1-07-thinning

WOBBLE = [0.02, -0.03, 0.04, -0.01, 0.03, -0.04, 0.0, 0.03, -0.02, 0.04, -0.03, 0.01]


def soil(p):
    p.polygon([(0.0, 0.0), (12.4, 0.0), (12.4, -0.5), (0.0, -0.5)], fill=tint(BROWN, 0.55), color=None)
    p.segment((0.0, 0.0), (12.4, 0.0), color="ink", width=0.8)


@figure("l1-07-thinning-strip", size=(w(1), 3.5), panels=4, cols=2,
        alt="Four panels, each a side view of a row of young plants. Panel a, day 5: twelve small seedlings of almost the same height."
            " Panel b, leaves touch: twelve taller plants, six of them a little above the others. Panel c, shade: six tall plants, and"
            " between them six low plants that are brown and bent. Panel d, fewer and larger: six large plants whose leaves touch"
            " again.")
def thinning(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        p.view(0, 12.4, -0.5, 5.0)
        soil(p)
    for k in range(12):
        x = 0.7 + k
        shoot(p1, x, 0, 0.75 + 2 * WOBBLE[k], pairs=1, long=0.36, wide=0.24, stem=0.07)
        shoot(p2, x, 0, (1.95 if k % 2 == 0 else 1.5) + WOBBLE[k], pairs=2, long=0.62, wide=0.36, stem=0.10)
    for k in range(6):
        shoot(p3, 2.0 + 2 * k, 0, 1.15 + 2 * WOBBLE[k], pairs=2, long=0.55, wide=0.30, stem=0.08, dead=True, lean=-0.45 if k % 2 else 0.45)
    for k in range(6):
        shoot(p3, 1.05 + 2 * k, 0, 3.1 + 2 * WOBBLE[k], pairs=3, long=0.98, wide=0.60, stem=0.15)
        shoot(p4, 1.2 + 2 * k, 0, 4.2 + 2 * WOBBLE[k + 3], pairs=4, long=1.08, wide=0.72, stem=0.24)
    p1.caption = "day 5"
    p2.caption = "leaves touch"
    p3.caption = "shade"
    p4.caption = "fewer and larger"
