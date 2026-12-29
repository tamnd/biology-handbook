"""E4, Chapter 4, fig:e4-04-oxygen-tub (05-the-long-wait-for-oxygen.md). The oxygen of the air as a store with a tap and drains."""

from _e4_04 import CODE, say, tub, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.95


@figure("e4-04-oxygen-tub", size=(W, H), aspect="equal",
        alt="Two drawings of the same bath tub. Left, before 2.4 billion years ago: a thin stream runs from the tap, two open drains are labelled volcanic gases and dissolved iron, and only a"
            " film of water covers the bottom. Right, today: the tub is well filled, and one drain labelled rotting rocks takes as much as the tap gives.")
def tubs(c):
    c.view(0, W, 0, H)
    y, wide, high = 0.86, 2.0, 0.95
    tub(c, 1.32, y, wide, high, 0.06, tap=0.06, drains=((-0.38, 0.09), (0.42, 0.09)))
    tub(c, 3.98, y, wide, high, 0.74, tap=0.09, drains=((0.0, 0.09),))
    c.segment((W / 2, 0.1), (W / 2, H - 0.1), color="light", width=0.8)
    say(c, 1.32, 2.82, "\\textbf{before 2.4 billion years ago}")
    say(c, 3.98, 2.82, "\\textbf{today}")
    for x in (1.32, 3.98):
        say(c, x - 0.38, y + high + 0.42, "makers of oxygen", pos="right", gap=0)
    say(c, 0.94, 0.3, ["volcanic", "gases"])
    say(c, 1.74, 0.3, ["dissolved", "iron"])
    say(c, 3.98, 0.3, "rotting rocks")
    say(c, 1.32, y + 0.36, "almost empty")
    say(c, 4.05, y + 0.36, "oxygen in the air")
