"""G1, Chapter 15, fig:norm-of-reaction. Three norms of reaction for plant height against altitude, drawn to show the
crossing pattern the yarrow of Clausen, Keck and Hiesey gave: the lowland genotype is tallest low down and shortest
high up, the alpine genotype the reverse, and the lines cross so none is tallest everywhere. A worked illustration.
"""

from _g1_15 import CODE, w  # noqa: F401
from bhb.figlib import figure

XS = [2.0, 5.0, 8.0]
LOWLAND = [5.3, 3.0, 1.4]
MIDDLE = [3.8, 2.0, 2.5]
ALPINE = [2.0, 2.4, 3.8]
YBASE = 0.9


def draw_line(c, ys, color, label):
    pts = list(zip(XS, [YBASE + y for y in ys]))
    c.path(pts, color=color, width=1.4)
    for p in pts:
        c.point(p, color=color, r=2.4)
    c.text((XS[-1] + 0.2, pts[-1][1]), label, pos="right", size="footnotesize", color=color)


@figure("g1-15-norm-of-reaction", size=(w(0.95), 3.2), aspect="auto",
        alt="A line graph. The bottom axis runs from low through middle to high altitude; the side axis is"
            " plant height, from short to tall. Three lines, one for each of three genotypes, run across the"
            " graph with a marked point at each altitude. The lowland genotype starts tall at low altitude and"
            " falls steeply to short at high altitude. The alpine genotype starts the shortest at low altitude"
            " and rises towards high altitude, where it is the tallest of the three. The middle genotype starts"
            " between them, is the shortest at middle altitude, ends between them, and crosses both. The lines"
            " cross near the middle altitude, so no one line is highest all the way across. A note reads the"
            " lines cross: no genotype is tallest everywhere. The heights are a worked illustration of the"
            " pattern Clausen, Keck and Hiesey reported.")
def norm_of_reaction(c):
    # axes
    c.segment((1.2, YBASE), (10.2, YBASE), color="ink", width=1.0)
    c.segment((1.2, YBASE), (1.2, YBASE + 5.9), color="ink", width=1.0)
    c.text((1.3, YBASE + 6.2), "plant height", pos="right", size="footnotesize", color="mutedtext")
    c.text((1.0, YBASE + 5.5), "tall", pos="left", size="footnotesize", color="mutedtext")
    c.text((1.0, YBASE + 0.3), "short", pos="left", size="footnotesize", color="mutedtext")
    for x, lab in zip(XS, ["low", "middle", "high"]):
        c.text((x, YBASE - 0.15), lab, pos="below", size="footnotesize", color="mutedtext")
    c.text((5.0, YBASE - 0.7), "altitude", pos="below", size="footnotesize", color="mutedtext")

    draw_line(c, LOWLAND, "accent", "lowland")
    draw_line(c, MIDDLE, "muted", "middle")
    draw_line(c, ALPINE, "ink", "alpine")

    c.text((5.9, YBASE + 5.6), "the lines cross: no genotype is tallest everywhere", pos="center",
           size="footnotesize", color="mutedtext")
