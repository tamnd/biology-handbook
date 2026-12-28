"""E1, Chapter 2, fig:e1-02-breeder. The loop of the breeder, and the oil of the Illinois maize lines
(Li et al. 2019: 4.69 percent at the start, 20.37 after 100 generations, 0.05 after 85)."""

from _e1_02 import CODE, frame, maize, w  # noqa: F401
from bhb.figlib import figure, tint

START, HIGH, LOW = 4.69, (100, 20.37), (85, 0.05)


@figure("e1-02-breeder", size=(w(1), 2.7), panels=2, cols=2, ratios=[1, 1.1], aspect="auto",
        alt="Two parts. On the left, a loop of three steps joined by arrows: ears of maize that differ in oil, the best"
            " ears chosen, and the chosen ears sown, with an arrow back to the start. On the right, a chart of oil in the"
            " grain in percent against generations of selection from 0 to 100. Both lines start at 4.69 percent. A red"
            " dashed line rises to 20.37 percent at generation 100, labelled high line. A grey dashed line falls to 0.05"
            " percent at generation 85, labelled low line.")
def breeder(left, right):
    c = left
    c.view(0, 7.5, 0, 7.6)
    for k, f in enumerate((0.85, 0.2, 0.6, 0.95)):
        maize(c, 2.55 + 0.75 * k, 6.5, 0.72, shade=tint("accent", f))
    c.text((3.7, 5.55), "ears differ in oil", pos="center", size="footnotesize")
    maize(c, 6.35, 2.75, 0.78, shade=tint("accent", 0.2))
    c.text((6.0, 1.75), "choose the best", pos="center", size="footnotesize")
    for k in range(3):
        x = 0.65 + 0.55 * k
        c.spline([(x, 2.3), (x + 0.03, 2.7), (x - 0.04, 3.1)], color="muted", width=1.2)
        c.spline([(x, 2.6), (x + 0.2, 2.85), (x + 0.24, 3.05)], color="muted", width=1.0)
    c.segment((0.3, 2.3), (2.1, 2.3), color="ink", width=1.0)
    c.text((1.4, 1.75), "sow the chosen", pos="center", size="footnotesize")
    c.spline([(5.7, 6.4), (6.25, 5.6), (6.4, 4.1)], color="accent", width=1.4, arrow="->")
    c.spline([(5.6, 2.8), (4.05, 2.55), (2.5, 2.8)], color="accent", width=1.4, arrow="->")
    c.spline([(1.1, 3.6), (1.25, 5.2), (1.9, 6.4)], color="accent", width=1.4, arrow="->")
    c.caption = "the method"
    frame(right, 0, 110, 0, 24, drop=0.2, lift=0.12, x="generations of selection", y="oil in the grain (\\%)",
          xticks=[0, 25, 50, 75, 100], yticks=[0, 5, 10, 15, 20])
    right.segment((0, START), HIGH, color="accent", width=1.3, dash="dashed")
    right.segment((0, START), LOW, color="muted", width=1.3, dash="dashed")
    right.point((0, START), color="ink", r=2.6)
    right.point(HIGH, color="accent", r=2.6)
    right.point(LOW, color="muted", r=2.6)
    right.text((38, 17.2), "high line", pos="center", size="footnotesize", color="accent")
    right.text((88, 2.9), "low line", pos="center", size="footnotesize")
    right.caption = "the result"
