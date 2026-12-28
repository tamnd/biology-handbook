"""F1, Chapter 8, fig:summary. The chapter in one picture: the rule, a ladder of three scales with their crossing
times, and the reason a cell stays small or learns to pump: the distance is squared.
"""

from _f1_08 import CODE, KEY, D_SMALL, YEAR, time_dir, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-08-summary", size=(w(0.75), 2.45), aspect="equal",
        alt="A single panel. At the top, the rule t is about x squared over two D, written large. Below it a short"
            " ladder of three rungs, one for each scale: a bacterium one micrometre wide, crossed in about half a"
            " millisecond; a body cell twenty micrometres wide, crossed in about a fifth of a second; and a nerve one"
            " metre long, crossed in about sixteen years. An arrow beside the ladder shows the time climbing far"
            " faster than the distance. A note at the foot reads: the distance is squared, so a cell stays small or"
            " learns to pump.")
def summary(c):
    # the unit of the canvas is one inch
    assert abs(time_dir(1, D_SMALL) - 5e-4) < 1e-12
    assert abs(time_dir(20, D_SMALL) - 0.2) < 1e-9
    assert abs(time_dir(1e6, D_SMALL) / YEAR - 15.84) < 0.1
    # the rule, written large
    c.label((1.98, 2.17), r"t \approx \dfrac{x^2}{2D}", pos="center", size="Large")
    # a ladder of three rungs, rising
    rungs = [(0.62, "bacterium, 1 $\\mu$m", "$\\approx$ 0.5 ms"), (1.04, "body cell, 20 $\\mu$m", "$\\approx$ 0.2 s"),
             (1.46, "nerve, 1 m", "$\\approx$ 16 years")]
    for y, name, t in rungs:
        c.segment((0.1, y), (2.9, y), color="muted", width=1.0)
        c.text((0.15, y + 0.03), "\\strut " + name, pos="above right", size="footnotesize", gap=0)
        c.text((2.85, y + 0.03), "\\strut " + t, pos="above left", size="footnotesize", color=KEY, gap=0)
    # the time climbs far faster than the distance
    c.segment((3.15, 0.6), (3.15, 1.65), color=KEY, width=1.4, arrow="->")
    c.text((3.22, 1.12), "time", pos="right", size="footnotesize", color=KEY, gap=0)
    c.text((1.98, 0.3), "\\strut The distance is squared:", pos="center", size="footnotesize")
    c.text((1.98, 0.12), "\\strut a cell stays small or learns to pump.", pos="center", size="footnotesize")
