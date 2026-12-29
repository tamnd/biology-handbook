"""F5, Chapter 8, fig:f5-08-late-brake (02-a-late-brake-on-growth.md). The logistic equation with a delay, from a tenth
of K, for three values of growth rate times delay."""

from _f5_08 import CODE, axes, late_logistic, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.7)


@figure("f5-08-late-brake", size=SIZE,
        alt="Three curves of a population against time in delays, all from a tenth of K. The solid curve for 0.3 climbs to"
            " K and stays. The dashed curve for 1.0 passes K, swings a few times and settles. The dotted curve for 1.8"
            " keeps swinging between 0.2 and 2.3 times K.")
def brake(c):
    sheet(c, *SIZE)
    f = axes(c, (0, 20), (0, 2.5), (0.5, 0.5, 3.9, 2.2), [(t, str(t)) for t in range(0, 21, 4)],
             [(0, "0"), (1, "$K$"), (2, "$2K$")], "time, in delays", "number of animals")
    c.segment(f(0, 1), f(20, 1), color="light", width=0.6)
    for r, dash, name, y in ((1.8, "dotted", "$r\\tau = 1.8$", 1.62), (1.0, "dashed", "$r\\tau = 1.0$", 1.22),
                             (0.3, "solid", "$r\\tau = 0.3$", 0.8)):
        ts, xs = late_logistic(r, 20)
        c.path([f(t, x) for t, x in zip(ts[::5], xs[::5])], color="accent" if r == 1.8 else "ink",
               width=1.4 if dash == "dotted" else 1.1, dash=dash)
        color, level = "accent" if r == 1.8 else "ink", f(0, y)[1]
        c.segment((4.08, level), (4.36, level), color=color, width=1.2, dash=dash)
        c.text((4.42, level), "\\strut " + name, pos="right", gap=0, color=color)
