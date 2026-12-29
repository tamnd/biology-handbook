"""L1, Chapter 12, fig:l1-12-three-ways. Three ways in which seaweed B can follow seaweed A on a stone, and what the
taking away of A shows. Our own drawing."""

from _l1_12 import CODE, STONE, boulder, lump, say, sign, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.95
COLS = (1.62, 3.05, 4.48)
RED = tint("accent", 0.20)


def seaweed_a(c, x, y):
    """A low green sheet with a wavy edge."""
    c.spline([(x - 0.21, y), (x - 0.24, y + 0.10), (x - 0.13, y + 0.08), (x - 0.08, y + 0.17), (x + 0.02, y + 0.10), (x + 0.10, y + 0.17), (x + 0.15, y + 0.07), (x + 0.24, y + 0.10), (x + 0.20, y)],
             closed=True, fill=tint("plastid", 0.45), color="ink", width=0.8)


def seaweed_b(c, x, y, s):
    """A red seaweed with forked branches, s high."""
    for a, b in ((-0.42, 0.72), (0.0, 1.0), (0.42, 0.72)):
        c.spline([(x, y), (x + 0.25 * a * s, y + 0.45 * b * s), (x + 0.75 * a * s, y + 0.80 * b * s)], color=RED, width=2.4)
        for m in (-1, 1):
            c.segment((x + 0.72 * a * s, y + 0.77 * b * s), (x + (0.75 * a + 0.16 * m) * s, y + b * s), color=RED, width=2.0)


@figure("l1-12-three-ways", size=(W, H), aspect="equal",
        alt="Three columns: help, tolerance and blocking. In the upper row each stone carries a low green seaweed A and a small red seaweed B, joined by a dashed arrow with a plus, by a zero"
            " or by a dashed arrow with a minus. In the lower row A has been taken away: under help the stone is bare, under tolerance B has the same size as above, and under blocking B is"
            " large.")
def three_ways(c):
    c.view(0, W, 0, H)
    up, low = 1.62, 0.30
    say(c, 0.02, up + 0.32, "with A", pos="right")
    say(c, 0.02, low + 0.42, "A taken", pos="right")
    say(c, 0.02, low + 0.25, "away", pos="right")
    c.segment((0.02, 1.36), (W - 0.02, 1.36), color="muted", width=0.6)
    for x, name, what in zip(COLS, ("help", "tolerance", "blocking"), "+0-", strict=True):
        say(c, x, H - 0.10, name)
        for y in (up, low):
            boulder(c, x, y - 0.18, 0.60, 0.42, key=name)
        top = up + 0.20
        seaweed_a(c, x - 0.30, top)
        seaweed_b(c, x + 0.32, top, 0.27)
        say(c, x - 0.30, top + 0.34, "A")
        say(c, x + 0.32, top + 0.43, "B")
        if what != "0":
            c.path([(x - 0.18, top + 0.38), (x, top + 0.56), (x + 0.19, top + 0.47)], color="ink", width=1.2, dash="dashed", arrow="->")
        sign(c, x + 0.0, top + (0.56 if what != "0" else 0.42), what)
        low_top = low + 0.20
        if what != "+":
            s = 0.27 if what == "0" else 0.56
            seaweed_b(c, x + 0.10, low_top, s)
            say(c, x + 0.10 + (0.26 if what == "0" else 0.42), low_top + 0.7 * s, "B")
        else:
            say(c, x, low_top + 0.16, "bare")
