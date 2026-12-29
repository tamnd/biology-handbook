"""F5, Chapter 11, fig:f5-11-threshold (05-running-the-four-equations.md). (a) The voltage after four pushes. (b) The
greatest voltage after 80 pushes from 0.25 to 20 mV. All computed from the four equations at 6.3 degrees."""

from _f5_11 import CODE, axes, nums, run, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.75)


@figure("f5-11-threshold", size=SIZE,
        alt="Panel a: the voltage over 6 milliseconds after four pushes. After 90 it goes at once to 108, after 15 to 105"
            " at 1.2 milliseconds. After 7 it waits for two milliseconds and then shoots up to 102. After 6 it sinks"
            " below zero. Panel b: the greatest voltage against the push from 0 to 20 millivolts, with a jump at 6.5 to"
            " about 100.")
def threshold(c):
    sheet(c, *SIZE)
    words(c, 0.0, 2.5, "(a)", pos="right")
    f = axes(c, (0, 6), (-25, 122), (0.45, 0.5, 2.75, 2.2), nums(0, 2, 4, 6), nums(0, 50, 100), "milliseconds",
             "voltage from rest, mV")
    c.path([f(0, 0), f(6, 0)], color="light", width=0.6)
    for push in (90, 15, 7, 6):
        c.path([f(q[0], q[1]) for q in run(push, 6)[::4]], color="accent" if push == 7 else "ink",
               width=1.3, dash="dashed" if push == 6 else "solid")
    words(c, *f(0.42, 118), "90", pos="center", size="footnotesize")
    words(c, *f(1.3, 114), "15", pos="center", size="footnotesize")
    words(c, *f(4.0, 85), "7", pos="right", size="footnotesize", color="accent")
    words(c, *f(1.3, -11), "6", pos="right", size="footnotesize")
    words(c, 3.05, 2.5, "(b)", pos="right")
    g = axes(c, (0, 20), (0, 115), (3.45, 0.5, 4.95, 2.2), nums(0, 5, 10, 15, 20), nums(0, 50, 100), "push, mV",
             "highest voltage, mV")
    for i in range(1, 81):
        push = 0.25 * i
        c.point(g(push, max(q[1] for q in run(push, 20, dt=0.01))), r=1.0)
    c.path([g(6.5, 14), g(6.5, 90)], color="muted", width=0.6, dash="dashed")
    words(c, *g(7.2, 45), "6.5 mV", pos="right")
