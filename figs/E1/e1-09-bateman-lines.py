"""E1, Chapter 9, fig:e1-09-bateman-lines (03-who-is-in-short-supply.md). Young against mates in Bateman's flies. Data: the
means of series 5 and 6 as tabled by Jones and others 2000, and the lines of all series from Snyder and Gowaty 2007."""

from _e1_09 import CODE, frame, sheet, w, words  # noqa: F401
from bhb.figlib import figure

MALES, FEMALES = [0, 45.2, 77.0, 125.0], [0, 71.4, 65.1, 77.8]


@figure("e1-09-bateman-lines", size=(w(1), 2.75), panels=2, cols=2,
        alt="Two graphs of the number of young against the number of mates, 0 to 3. In the last two series the line of the males"
            " is steep and that of the females almost flat. In all six series both lines climb, that of the males a little"
            " steeper.")
def bateman(a, b):
    for p, cap, male, female in ((a, "the last two series", (3.1, 39.5), (63.5, 2.4)), (b, "all six series", (5.4, 28.5), (12.95, 20.83))):
        sheet(p, 6.5, 5.9)
        p.caption = cap
        f = frame(p, (0, 3.25), (0, 140), (0.95, 1.15, 6.2, 5.0), [0, 1, 2, 3], [0, 40, 80, 120], "number of mates", "number of young")
        p.segment(f(0, male[0]), f(3.15, male[0] + male[1] * 3.15), color="accent", width=1.6)
        p.segment(f(0, female[0]), f(3.15, female[0] + female[1] * 3.15), color="ink", width=1.4, dash="dashed")
        if p is a:
            for i in range(4):
                p.point(f(i, MALES[i]), r=2.6, color="accent")
                p.point(f(i, FEMALES[i]), r=2.6, color="ink", hollow=True)
            words(p, *f(1.72, 112), "males")
            words(p, *f(2.62, 50), "females")
        else:
            words(p, *f(1.95, 88), "males")
            words(p, *f(2.85, 52), "females")
