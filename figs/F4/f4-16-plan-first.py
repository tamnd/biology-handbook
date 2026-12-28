"""F4, Chapter 16, fig:plan-first. The false-alarm rate, when the treatment does nothing, for one planned test and

for a flexible analysis that tries twenty tests and reports the first to pass. The planned test holds the rate at the
1 in 20 the line promises; the flexible analysis lets noise cross the line again and again.
"""

from _f4_16 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("Two bars on an axis from nought to 0.6 show the chance of a false alarm when the treatment does nothing. The left bar, headed one planned"
       " test, rises to one in twenty, the level the team chose, and is marked this is the rate the line promises. The"
       " right bar, headed twenty tests tried until one passes, rises far higher, to about thirteen in twenty, and"
       " is marked the rate once the choices are left open. A dotted line across both bars marks the one in twenty level. A note"
       " reads a plan fixes the question, the test and the sample size before the data arrive, so the false-alarm"
       " rate stays at the line you drew.")

Y0, SCALE = 0.8, 4.2
MANY = 1 - 0.95 ** 20        # at least one false alarm in twenty independent tests
SZ = "scriptsize"


def ytop(rate):
    return Y0 + rate * SCALE


@figure("f4-16-plan-first", size=(w(0.9), 3.5), aspect="auto", alt=ALT)
def plan_first(c):
    # The axis: the chance of a false alarm.
    c.path([(0.6, Y0), (0.6, ytop(0.72))], color="ink", width=0.7, arrow="->")
    for rate in (0, 0.2, 0.4, 0.6):
        c.tick((0.6, ytop(rate)), (1, 0))
        c.label((0.6, ytop(rate)), f"{rate:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.text((0.0, ytop(0.72)), "chance of a false alarm", pos="above right")
    c.segment((0.6, Y0), (8.4, Y0), color="mutedtext", width=1.0)

    # Left bar: one planned test, rate 1 in 20.
    c.rounded_rect(1.4, Y0, 3.1, ytop(0.05), 0.03, color="ink", width=0.9, fill=tint("ink", 0.85))
    c.text((2.25, ytop(0.05) + 0.12), "1 in 20", pos="above", size=SZ)
    c.text((2.25, Y0 - 0.15), "one planned", pos="below", size=SZ)
    c.text((2.25, Y0 - 0.55), "test", pos="below", size=SZ)
    c.text((2.25, Y0 - 1.05), "the rate the line", pos="below", size=SZ, color="mutedtext")
    c.text((2.25, Y0 - 1.42), "promises", pos="below", size=SZ, color="mutedtext")

    # Right bar: many tried, rate 1 - 0.95**20 = 0.64, about 13 in 20.
    c.rounded_rect(5.0, Y0, 6.7, ytop(MANY), 0.03, color="accent", width=0.9, fill=tint("accent", 0.75))
    c.text((5.85, ytop(MANY) + 0.12), "about 13 in 20", pos="above", size=SZ, color="accent")
    c.text((5.85, Y0 - 0.15), "twenty tests tried", pos="below", size=SZ)
    c.text((5.85, Y0 - 0.55), "until one passes", pos="below", size=SZ)
    c.text((5.85, Y0 - 1.05), "the rate once the", pos="below", size=SZ, color="mutedtext")
    c.text((5.85, Y0 - 1.42), "choices are left open", pos="below", size=SZ, color="mutedtext")

    # The 1 in 20 level across both bars.
    c.segment((0.6, ytop(0.05)), (8.4, ytop(0.05)), color="mutedtext", width=0.7, dash="dotted")
    c.text((8.4, ytop(0.05)), "1 in 20", pos="right", size=SZ, color="mutedtext")

    c.text((4.8, ytop(0.72) + 1.4), "a plan fixes the question, the test and the sample size before the data",
           pos="center", size=SZ, color="mutedtext")
    c.text((4.8, ytop(0.72) + 1.02), "arrive, so the false-alarm rate stays at the line you drew",
           pos="center", size=SZ, color="mutedtext")
