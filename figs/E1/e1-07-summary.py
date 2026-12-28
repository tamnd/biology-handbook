"""E1, Chapter 7, fig:e1-07-summary. The three rules: the mean share stays, the variety falls, and Ns against 1."""

from _e1_07 import CODE, bead, cup_of, w, words  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph


@figure("e1-07-summary", size=(w(1), 2.6), panels=3, cols=3, aspect="equal",
        alt="Three panels. Panel a, one generation: a cup with four filled and six hollow beads, and arrows to three"
            " cups with six, three and three filled beads, with the words mean 4. Panel b, many generations: a graph of"
            " variety against time, with a curve for a small population that falls fast and a line for a large"
            " population that hardly falls. Panel c, chance or selection: a pair of scales that is level, with chance"
            " on the left pan and selection on the right pan, and below it the words N s far below 1, chance decides,"
            " and N s far above 1, selection decides.")
def summary(a, b, c):
    for p in (a, b, c):
        p.view(0, 1.62, 0, 2.0)
    cup_of(a, 0.32, 0.98, 4, r=0.055, wide=0.62, high=0.46)
    for y, n in ((1.5, 6), (0.93, 3), (0.36, 3)):
        a.arrow((0.68, 1.2 + 0.25 * (y - 0.93)), (0.96, y + 0.24), color="ink", width=0.9)
        cup_of(a, 1.3, y, n, r=0.055, wide=0.62, high=0.46)
    words(a, 1.3, 0.17, "mean 4")
    a.caption = "one generation"
    f = ph.Frame(b, (0, 60), (0, 0.35), box=(0.1, 0.35, 1.5, 1.7))
    b.segment(f(0, 0), (1.58, 0.35), width=0.7, arrow="->")
    b.segment(f(0, 0), (0.1, 1.78), width=0.7, arrow="->")
    b.path(f.fn(lambda x: 0.32 * 0.999 ** x, 0, 58, 30), color="ink", width=1.3, dash="dashed")
    b.path(f.fn(lambda x: 0.32 * 0.95 ** x, 0, 58, 60), color="accent", width=1.6)
    words(b, 0.02, 1.9, "variety", pos="right")
    words(b, 0.8, 0.17, "time")
    words(b, 1.5, 1.37, "large", pos="left")
    words(b, 0.68, 0.95, "small", pos="right")
    b.caption = "many generations"
    x, y, half = 0.81, 1.3, 0.42
    c.segment((x, y - 0.3), (x, y + 0.38), color="ink", width=1.2)
    c.segment((x - 0.17, y - 0.3), (x + 0.17, y - 0.3), color="ink", width=1.6)
    c.segment((x - half, y + 0.32), (x + half, y + 0.32), color="ink", width=1.2)
    for s, kind in ((-1, 1), (1, 0)):
        q = x + s * half
        c.path([(q - 0.17, y - 0.04), (q, y + 0.32), (q + 0.17, y - 0.04)], color="ink", width=0.8)
        c.segment((q - 0.2, y - 0.04), (q + 0.2, y - 0.04), color="ink", width=1.6)
        bead(c, q, y + 0.045, 0.07, kind)
    words(c, x - half, y + 0.5, "chance")
    words(c, x + half, y + 0.5, "selection")
    c.label((0.81, 0.78), r"Ns \ll 1", pos="center", size="footnotesize")
    words(c, 0.81, 0.6, "chance decides")
    c.label((0.81, 0.35), r"Ns \gg 1", pos="center", size="footnotesize")
    words(c, 0.81, 0.17, "selection decides")
    c.caption = "chance or selection"
