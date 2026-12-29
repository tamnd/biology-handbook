"""F7, Chapter 1, fig:f7-01-same-data. One table and two graphs: readings of one flask, and three flasks."""

from _f7_01 import CODE, COOL, COOL_READ, WARM, WARM_READ, bar, frame, head, inch, mean, say, sd  # noqa: F401
from bhb.figlib import figure

WIDE, HIGH = 1.9, 2.0


def panel(c, x0, title, groups, y_axis):
    at = frame(c, x0, 0, WIDE, HIGH, (0, 2), (0, 4), (), (0, 1, 2, 3, 4))
    for u, values, temp, hollow in ((0.5, groups[0], "25 °C", True), (1.5, groups[1], "37 °C", False)):
        m, s = mean(values), sd(values)
        c.segment(at(u - 0.27, m), at(u + 0.27, m), color="ink", width=1.3)
        x = at(u + 0.36, 0)[0]
        bar(c, x, at(u, m - s)[1], at(u, m + s)[1], "ink", 0.045)
        for k, v in enumerate(values):
            c.point(at(u + 0.17 * (k - 1), v), color="series1", hollow=hollow, r=2.7)
        say(c, at(u, 0)[0], -0.16, temp)
    say(c, x0 + WIDE / 2, -0.36, "$n = 3$")
    say(c, x0 + WIDE / 2, HIGH + 0.14, title)


@figure(
    "f7-01-same-data",
    size=(5.33, 2.9),
    alt=(
        "Two graphs with the same vertical axis, X divided by Pgk1 from 0 to 4. Panel a, one flask read three times: "
        "three points close together at 1.0 for 25 degrees and three at 2.7 for 37 degrees, with very short bars. "
        "Panel b, three flasks: points at 1.0, 0.8 and 1.2, and at 2.7, 3.4 and 2.9, with bars of 0.20 and 0.36."
    ))
def same_data(c):
    inch(c)
    panel(c, 0, "(a) one flask, three readings", (COOL_READ[0], WARM_READ[0]), True)
    panel(c, 2.72, "(b) three flasks", ([mean(v) for v in COOL_READ], [mean(v) for v in WARM_READ]), False)
    say(c, -0.3, HIGH + 0.38, "X divided by Pgk1", pos="right", gap=0)
