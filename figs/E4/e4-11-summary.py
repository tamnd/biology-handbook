"""E4, Chapter 11, fig:e4-11-summary (summary.md). The chapter on one page, in four fields.

Dates: tracks 354 to 359 million years, Long and co-workers (2025); bones 307 million years, Mann and co-workers (2023)."""

from _e4_11 import CODE, COAL, DARKWATER, MUD, PEAT, club_moss, dragon, egg, lead, say, skull, w, young_pole  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.6
XM, YM = 2.645, 1.82


@figure("e4-11-summary", size=(W, H), aspect="equal",
        alt="A page in four fields. The swamp: two giant club mosses over a black band of coal, with the words bark, peat, sinking ground. Rich air: a griffinfly and the words may have helped,"
            " not proven. The egg: an embryo in an egg with the words tracks 354 to 359, bones 307. Two branches: a fork with a skull of a synapsid on one side and of a reptile on the other,"
            " and below it the words jaw joint becomes hammer and anvil.")
def summary(c):
    c.view(0, W, 0, H)
    c.segment((XM, 0.05), (XM, H - 0.05), color="light", width=0.9)
    c.segment((0.05, YM), (W - 0.05, YM), color="light", width=0.9)
    # the swamp
    say(c, 0.1, 3.45, "The swamp", pos="right")
    x0, x1 = 0.1, 1.45
    for lo, hi, fill in ((1.95, 2.02, MUD), (2.02, 2.12, COAL), (2.12, 2.24, MUD), (2.24, 2.38, PEAT)):
        c.polygon([(x0, lo), (x1, lo), (x1, hi), (x0, hi)], fill=fill, color="ink", width=0.5)
    club_moss(c, 0.45, 2.4, 0.92, 0.06, share=0.72, depth=2, width=0.55, marks=False, leaf=0.055, grain=0.006)
    club_moss(c, 1.08, 2.4, 0.8, 0.055, share=0.7, depth=2, width=0.55, marks=False, leaf=0.055, grain=0.006)
    c.polygon([(x0, 2.38), (x1, 2.38), (x1, 2.43), (x0, 2.43)], fill=DARKWATER, color="ink", width=0.5)
    for y, t, to in ((2.92, "bark", (1.1, 2.74)), (2.55, "peat", (1.38, 2.32)), (2.18, "coal", (1.38, 2.07))):
        say(c, 1.72, y, t, pos="right")
        lead(c, (1.68, y - 0.04), to)
    c.arrow((2.36, 2.62), (2.36, 2.2), color="muted", width=1.2)
    say(c, 2.55, 1.96, "sinking ground", pos="left")
    # rich air
    say(c, XM + 0.12, 3.45, "Rich air", pos="right")
    dragon(c, 3.98, 2.93, 1.5, width=0.7, body=1.1, vein=0.3)
    say(c, 3.98, 2.16, ["may have helped,", "not proven"])
    # the egg
    say(c, 0.1, 1.65, "The egg", pos="right")
    egg(c, 0.76, 0.86, 0.6, 0.44)
    say(c, 1.5, 1.3, ["tracks:", "354 to 359"], pos="right")
    say(c, 1.5, 0.82, ["bones:", "307"], pos="right")
    say(c, 1.32, 0.22, "million years ago")
    # two branches
    say(c, XM + 0.12, 1.65, "Two branches", pos="right")
    c.path([(3.36, 0.98), (4.12, 0.6), (4.6, 0.98)], color="ink", width=1.3)
    c.segment((4.12, 0.3), (4.12, 0.6), color="ink", width=1.3)
    skull(c, 2.98, 1.11, 0.72, "one", width=0.6)
    skull(c, 4.24, 1.11, 0.72, "two", width=0.6)
    say(c, 3.36, 0.5, ["jaw joint becomes", "hammer and anvil"])
