"""F4, Chapter 13, fig:false-alarm. The chance of at least one false alarm climbs with the number of separate tests,
each at the five in a hundred level. One minus nought point nine five to the power of the number of tests.
"""

from _f4_13 import CODE, w  # noqa: F401
from _f4_page import page, plot
from bhb.figlib import figure

ALT = ("A rising curve on axes of the number of tests, from zero to twenty, against the chance of at least one false"
       " alarm, from zero to one. The curve starts low at one test, where the chance is the five in a hundred you"
       " chose, climbs through about a quarter at six tests, crosses a half near fourteen tests, and keeps rising"
       " toward one. Three points are marked: one test at five in a hundred, six tests at about a quarter, and"
       " fourteen tests a little past a half. A dotted line marks the half. The more tests you run on groups that are"
       " alike, the more likely a false alarm.")

SIZE = (w(0.9), 2.9)


def chance(t):
    return 1 - 0.95 ** t


@figure("f4-13-false-alarm", size=SIZE, alt=ALT)
def false_alarm(c):
    wid, _ = page(c, *SIZE)
    f = plot(c, (0, 20), (0, 1), (0.4, 0.45, wid - 0.25, 2.45), xlabel="number of tests",
             ylabel="chance of a false alarm", xticks=(0, 5, 10, 15, 20), yticks=(0, 0.5, 1))
    c.segment(f(0, 0.5), f(20, 0.5), color="muted", width=0.7, dash="dotted")
    c.curve(f.fn(chance, 0, 20), width=1.3)
    assert [round(chance(t), 2) for t in (1, 6, 14)] == [0.05, 0.26, 0.51]
    for t, name in ((6, "6 tests: 0.26"), (14, "14 tests: 0.51")):
        c.point(f(t, chance(t)), r=2.2)
        c.text(f(t, chance(t)) + (0.08, -0.13), name, pos="right", gap=0)
    # under the first point there is no room before the axis, so its name stands above the curve
    c.point(f(1, chance(1)), r=2.2)
    c.segment(f(1, chance(1)) + (0, 0.07), f(1, 0.26), color="muted", width=0.6)
    c.text(f(0.55, 0.31), "1 test: 0.05", pos="right", gap=0)
