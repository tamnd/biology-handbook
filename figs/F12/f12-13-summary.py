"""F12, Chapter 13, fig:f12-13-summary (summary.md). The line of a cold, the lock without a keyhole, and the dial that is turned up."""

from _f12_13 import COURSE, GREY, RED, germ, head, line, say, thermometer, w
from bhb.figlib import figure

W, H, LOW = w(1), 2.20, 0.30
A, B = 1.66, 3.76


def key(c, x, y):
    c.circle((x, y), 0.075, fill="white", color="ink", width=1.8)
    c.segment((x + 0.075, y), (x + 0.29, y), color="ink", width=2.0)
    for u in (0.28, 0.21):
        c.segment((x + u, y), (x + u, y - 0.075), color="ink", width=1.8)


def door(c, x, y, hole):
    c.polygon([(x, y), (x + 0.50, y), (x + 0.50, y + 0.92), (x, y + 0.92)], fill="white" if hole else RED, color="ink", width=1.2)
    if hole:
        c.circle((x + 0.12, y + 0.46), 0.045, fill="ink", color=None)
        c.polygon([(x + 0.10, y + 0.46), (x + 0.14, y + 0.46), (x + 0.16, y + 0.33), (x + 0.08, y + 0.33)], fill="ink", color=None)
        c.rounded_rect(x + 0.20, y + 0.58, x + 0.44, y + 0.70, 0.06, fill=GREY, color="ink", width=0.8)
    else:
        germ(c, x + 0.32, y + 0.64, 0.11, 0.5)


@figure("f12-13-summary", size=(W, H - LOW), aspect="equal",
        alt="Three panels. Your cold: a line that falls to day 3 and climbs back to day 10. The visitor: keys in front of a door with a keyhole, which is the bacterium, and a door without one, "
            "which is the virus. The fever: a thermometer with a red mark above the column, and an arrow that points up.")
def summary(c):
    c.view(0, W, LOW, H)
    for x in (A, B):
        c.segment((x, LOW + 0.04), (x, H - 0.06), color="light", width=0.8)
    head(c, A / 2, H - 0.13, "Your cold")
    head(c, (A + B) / 2, H - 0.13, "The visitor")
    head(c, (B + W) / 2, H - 0.13, "The fever")

    def at(d):
        return 0.12 + (A - 0.32) * (d - 1) / 9
    c.segment((0.08, 1.70), (A - 0.14, 1.70), color="muted", width=0.8)
    line(c, *[(at(d), 1.70 - 0.82 * v) for d, v in COURSE], color="accent", width=2.2)
    for d in (3, 10):
        c.segment((at(d), 0.80), (at(d), 0.74), color="ink", width=0.9)
    c.segment((0.08, 0.80), (A - 0.14, 0.80), color="ink", width=0.9)
    say(c, at(3), 0.60, "day 3")
    say(c, at(10) + 0.08, 0.60, "day 10", pos="left")
    for x, hole, name in ((A + 0.48, True, "bacterium"), (A + 1.54, False, "virus")):
        door(c, x, 0.84, hole)
        key(c, x - 0.34, 1.30)
        say(c, x + 0.24, 0.60, name)
    thermometer(c, B + 0.62, 1.08, 1.70, 37, 39, wide=0.14)
    c.arrow((B + 1.02, 1.20), (B + 1.02, 1.66), color="accent", width=2.2)
    say(c, (B + W) / 2, 0.60, "the target goes up")
