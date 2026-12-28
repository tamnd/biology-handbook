"""E1, Chapter 11, fig:e1-11-who-calls (01-a-helper-who-pays.md). Who is hunted and who calls among Belding's ground
squirrels, from the counts of Sherman (1977)."""

from _e1_11 import CODE, GREY, bars, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("e1-11-who-calls", size=(w(0.95), 6.3 / 2.54), aspect="equal",
        alt="Two bar charts. Panel a, hunted by the predator, in each hundred: callers 13, silent squirrels 5. Panel b,"
            " visits with a call, in each hundred: only females in view 85, only males in view 18.")
def who_calls(c):
    hunted, silent, females, males = 100 * 14 / 107, 100 * 8 / 168, 100 * 40 / 47, 100 * 4 / 22
    assert [round(v) for v in (hunted, silent, females, males)] == [13, 5, 85, 18]
    sheet(c, 12.75, 6.3)
    on = tint("accent", 0.4)
    words(c, 0.0, 5.95, "(a) hunted, in each hundred", pos="right")
    bars(c, (0.75, 1.05, 5.75, 5.2), 15, 5, [(hunted, "13", "callers", on), (silent, "5", "silent", GREY)])
    words(c, 6.7, 5.95, "(b) visits with a call, in each hundred", pos="right")
    bars(c, (7.6, 1.05, 12.6, 5.2), 100, 20, [(females, "85", "only females", on), (males, "18", "only males", GREY)])
    words(c, 10.1, 0.25, "squirrels in view")
