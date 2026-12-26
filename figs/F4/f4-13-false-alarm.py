"""F4, Chapter 13, fig:false-alarm. The chance of at least one false alarm climbs with the number of separate tests,
each at the five in a hundred level. One minus nought point nine five to the power of the number of tests.
"""

from _f4_13 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A rising curve on axes of the number of tests, from zero to twenty, against the chance of at least one false"
       " alarm, from zero to one. The curve starts low at one test, where the chance is the five in a hundred you"
       " chose, climbs through about a quarter at six tests, crosses a half near fourteen tests, and keeps rising"
       " toward one. Three points are marked: one test at five in a hundred, six tests at about a quarter, and"
       " fourteen tests just past a half. A dotted line marks the half. The more tests you run on groups that are"
       " alike, the more likely a false alarm.")

VHI = 20


def chance(t):
    return 1 - 0.95 ** t


@figure("f4-13-false-alarm", size=(w(0.85), 3.0), aspect="auto", alt=ALT)
def false_alarm(c):
    c.axes(0, VHI, 0, 1.0, xlabel=r"\text{number of tests}", ylabel=r"\text{chance of a false alarm}",
           xticks=(0, 5, 10, 15, 20), yticks=(0, 0.5, 1.0))
    c.segment((0, 0.5), (VHI, 0.5), color="light", width=0.6, dash="dotted")
    c.function(chance, 0.0, VHI, n=200, color="accent", width=1.3)
    for t in (1, 6, 14):
        c.point((t, chance(t)), color="ink", r=1.8)
    c.label((1, chance(1)), r"\text{1 test}", pos="above right", size="scriptsize", color="mutedtext")
    c.label((6, chance(6)), r"\text{6 tests}", pos="above left", size="scriptsize", color="mutedtext")
    c.label((14, chance(14)), r"\text{14 tests}", pos="below right", size="scriptsize", color="mutedtext")
