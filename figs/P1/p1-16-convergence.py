"""P1, Chapter 16, fig:p1-16-convergence (mech:p1-16-like-places, section 1). Two lines of plants, cactus and spurge, that take one form in a dry place."""

from _p1_16 import STEM, ball, cup, dots_ground, head, leaf, open_flower, rod, shrub, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.12
VW, VH = 1.30, 2.72
LOW, HIGH = 0.14, 1.54


def seedling(c, x, y, s=0.12):
    rod(c, [(x, y), (x, y + s)], 0.03, STEM, width=0.5, n=8)
    for m in (1, -1):
        leaf(c, (x, y + s), 90 - m * 55, 0.09, 0.045, width=0.4, rib=False)


@figure("p1-16-convergence", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four panels in a row, each with an upper line and a lower line of plants on dry ground. Panel a: above a leafy shrub with a round flower, below a leafy shrub with "
            "a small cup. Panel b: in each line three shrubs with stems of different thickness. Panel c: in each line the thick-stemmed plant stands with seedlings beside it, "
            "and two thin ones are dry and bare. Panel d: above a ribbed ball with a round flower, below a ribbed ball with a small cup.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, VW, 0, VH)
        for y, k in ((LOW, 1), (HIGH, 2)):
            dots_ground(c, 0.03, VW - 0.03, y, seed=k)
    for y, flower, word in ((HIGH, "round", "cactus line"), (LOW, "cup", "spurge line")):
        shrub(a, 0.62, y, 0.74, thick=0.06, flower=flower)
        head(a, 0.04, y + 1.08, word, pos="right")
        for x, t, s in ((0.23, 0.05, 0.50), (0.66, 0.11, 0.50), (1.08, 0.19, 0.50)):
            shrub(b, x, y, s, thick=t, size=1.15 - 2.6 * t)
        for x, t in ((0.20, 0.05), (0.52, 0.07)):
            shrub(d, x, y, 0.50, thick=t, dry=True)
        shrub(d, 0.97, y, 0.66, thick=0.22, size=0.55)
        for x in (0.74, 0.86, 1.19):
            seedling(d, x, y)
        ball(e, 0.65, y + 0.34, 0.37, "cactus" if flower == "round" else "spurge", width=0.7)
        if flower == "round":
            open_flower(e, 0.65, y + 0.64, 0.30, width=0.5)
        else:
            cup(e, 0.65, y + 0.63, 0.16, width=0.6)
    a.caption = "thin leaves"
    b.caption = "stems differ"
    d.caption = "after bad years"
    e.caption = "one form"
