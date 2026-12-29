"""E4, Chapter 10, fig:e4-10-ghost-tree (05-tracks-in-a-quarry.md). Four branches against time, if animals with digits made the pits of Zachełmie."""

from _e4_10 import CODE, line, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.3
ROWS = {"E": 2.92, "P": 2.3, "T": 1.68, "L": 1.06}
FORKS = (397.0, 394.5, 392.0)   # the ages of the forks are not known; the drawing only asks that they lie before 390


def at(t):
    """The place of an age, in million years ago; the past is at the left."""
    return 0.3 + (400 - t) / 45 * 4.75


@figure("e4-10-ghost-tree", size=(W, H), aspect="equal",
        alt="A tree drawn against time, from 400 million years ago at the left to 355 at the right. Four branches: Eusthenopteron, Panderichthys, Tiktaalik and its near relatives, and animals"
            " with limbs. Full bars show where bones are found: 382 to 372, about 385, 382 to 372, and 376 to 359. Dashed lines run back from each bar to the forks. A hollow diamond at 390 on"
            " the line of the animals with limbs marks the pits of Zachełmie, and all the forks lie before it.")
def ghost(c):
    c.view(0, W, 0, H)
    c.segment((at(390), 0.46), (at(390), 3.2), color="muted", width=0.7)
    lows = {"E": (ROWS["E"] + (ROWS["P"] + (ROWS["T"] + ROWS["L"]) / 2) / 2) / 2, "P": (ROWS["P"] + (ROWS["T"] + ROWS["L"]) / 2) / 2, "T": (ROWS["T"] + ROWS["L"]) / 2}
    bars = {"E": (382, 372), "P": (386, 384), "T": (382, 372), "L": (376, 359)}
    f1, f2, f3 = (at(f) for f in FORKS)
    dash = dict(width=1.3, dash="dashed")
    line(c, (at(400), lows["E"]), (f1, lows["E"]), **dash)
    line(c, (f1, lows["P"]), (f1, ROWS["E"]), (at(382), ROWS["E"]), **dash)
    line(c, (f1, lows["P"]), (f2, lows["P"]), **dash)
    line(c, (f2, lows["T"]), (f2, ROWS["P"]), (at(386), ROWS["P"]), **dash)
    line(c, (f2, lows["T"]), (f3, lows["T"]), **dash)
    line(c, (f3, lows["T"]), (f3, ROWS["T"]), (at(382), ROWS["T"]), **dash)
    line(c, (f3, lows["T"]), (f3, ROWS["L"]), (at(376), ROWS["L"]), **dash)
    for k, (a, b) in bars.items():
        y = ROWS[k]
        c.polygon([(at(a), y - 0.07), (at(b), y - 0.07), (at(b), y + 0.07), (at(a), y + 0.07)], fill="membrane", color="ink", width=0.8)
    x, y, r = at(390), ROWS["L"], 0.1
    c.polygon([(x - r, y), (x, y + r), (x + r, y), (x, y - r)], fill="white", color="ink", width=1.4)
    say(c, x + 0.1, y - 0.23, "pits of Zachełmie", pos="right")
    for k, t in (("E", "\\textit{Eusthenopteron}"), ("P", "\\textit{Panderichthys}"), ("T", "\\textit{Tiktaalik} and near relatives"), ("L", "animals with limbs")):
        say(c, at(388.6), ROWS[k] + 0.2, t, pos="right")
    c.segment((at(400), 0.46), (at(355), 0.46), color="ink", width=1.0)
    for t in (400, 390, 380, 370, 360):
        c.segment((at(t), 0.46), (at(t), 0.4), color="ink", width=1.0)
        say(c, at(t), 0.3, str(t))
    say(c, at(377.5), 0.1, "million years ago")
