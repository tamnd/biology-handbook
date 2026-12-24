"""F1, Chapter 8, fig:summary. The chapter in one picture: the rule, a ladder of three scales with their crossing
times, and the reason a cell stays small or learns to pump: the distance is squared.
"""

from _f1_08 import CODE, KEY, D_SMALL, YEAR, time_dir, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-08-summary", size=(w(0.75), 3.2), aspect="auto",
        alt="A single panel. At the top, the rule t is about x squared over two D, written large. Below it a short"
            " ladder of three rungs, one for each scale: a bacterium one micrometre wide, crossed in about half a"
            " millisecond; a body cell twenty micrometres wide, crossed in about a fifth of a second; and a nerve one"
            " metre long, crossed in about sixteen years. An arrow beside the ladder shows the time climbing far"
            " faster than the distance. A note at the foot reads: the distance is squared, so a cell stays small or"
            " learns to pump.")
def summary(c):
    assert abs(time_dir(1, D_SMALL) - 5e-4) < 1e-12
    assert abs(time_dir(20, D_SMALL) - 0.2) < 1e-9
    assert abs(time_dir(1e6, D_SMALL) / YEAR - 15.84) < 0.1

    # the rule, written large
    c.label((5.0, 9.4), r"t \approx \dfrac{x^2}{2D}", pos="center", size="Large")

    # a ladder of three rungs, rising
    rungs = [(1.8, r"bacterium, 1 $\mu$m", "~0.5 ms"), (4.2, r"body cell, 20 $\mu$m", "~0.2 s"),
             (6.6, "nerve, 1 m", "~16 yr")]
    for y, name, t in rungs:
        c.segment((1.2, y), (6.2, y), color="muted", width=1.0)
        c.text((1.3, y + 0.35), name, pos="right", size="footnotesize")
        c.text((6.1, y + 0.35), t, pos="left", size="footnotesize", color=KEY)

    # the time climbs far faster than the distance
    c.segment((7.4, 1.6), (7.4, 7.0), color=KEY, width=1.4, arrow="->")
    c.label((7.4, 4.3), "time", pos="right", size="footnotesize", color=KEY, math=False)

    c.text((5.0, 0.4), "The distance is squared: a cell stays small or learns to pump.",
           pos="center", size="footnotesize")
