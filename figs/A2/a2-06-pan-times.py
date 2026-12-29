"""A2, Chapter 6, fig:a2-06-pan-times (05-a-hand-on-a-hot-pan.md). Three rows on one line of time. The arrival times come from the example of the section, the answers from Ploner and others 2002 and the time of the arm from Floeter and others 1998."""

from _a2_06 import MAIN, SHADE, SKIN, fist, flame, head, open_hand, pan, say, w
from _a2_body import Body, outlines
from bhb.figlib import figure

W, H = w(1), 3.05
ARRIVE = (0.90 / 20, 0.90 / 10, 0.90 / 1.0)
assert [round(1000 * t) for t in ARRIVE] == [45, 90, 900]
X0, X1 = 1.50, W - 0.16


@figure("a2-06-pan-times", size=(W, H), aspect="equal",
        alt="A line of time from 0 to 1.3 seconds after the nerve endings in the finger fire. Three rows. Row 1, the hand: a bar from the finger to the cord between 45 and 90 "
            "milliseconds, then a mark for the arm muscles that begin to pull at about 100. Row 2, the first pain: a mark at 378 milliseconds, when people answered to it. Row 3, the "
            "second pain: the slow fibres arrive at the cord at 900, and people answered at 1148. Beside the rows are small drawings of a hand on a pan, a hand in the air and a head.")
def pan_times(c):
    c.view(0, W, 0, H)
    X = lambda ms: X0 + ms / 1300 * (X1 - X0)         # noqa: E731
    rows = (2.42, 1.50, 0.86)
    for t in range(0, 1201, 200):
        c.segment((X(t), 0.44), (X(t), 0.39), color="ink", width=0.8)
        say(c, X(t), 0.27, f"{t:,}")
    c.arrow((X0, 0.44), (X1 + 0.10, 0.44), color="ink", width=1.0)
    say(c, X1 + 0.10, 0.09, "milliseconds after the nerve endings fire", pos="left")
    # the hand
    y = rows[0]
    pan(c, 0.36, y - 0.16, 0.56)
    flame(c, 0.78, y - 0.43, 0.44)
    flame(c, 0.94, y - 0.43, 0.44)
    fist(c, 0.24, y - 0.155, 0.40)
    open_hand(c, 0.20, y + 0.22, 0.52, 18)
    head(c, X(130), y + 0.24, "the hand", pos="right")
    c.polygon([(X(45), y - 0.11), (X(90), y - 0.11), (X(90), y + 0.11), (X(45), y + 0.11)], fill=SHADE, color="ink", width=1.0)
    c.segment((X(100), y - 0.24), (X(100), y + 0.24), color="accent", width=2.4)
    say(c, X(130), y + 0.04, "at the cord 45 to 90", pos="right")
    say(c, X(130), y - 0.15, "arm muscles about 100", pos="right", color="accent")
    # the two pains
    for y, t, tone in ((rows[1], 378, "accent"), (rows[2], 1148, SHADE)):
        b = Body(c, view="side", at=(0.62, y), s=0.52 / 290, about=(0, 1590))
        skin = [p for p in outlines("surface/skin", "side")[0][0] if p[1] > 1440]
        c.polygon([b.p(*p) for p in skin], fill=SKIN, color="ink", width=0.9)
        b.draw("nerves/brain", fill=tone, width=0.6, layer=MAIN)
        c.segment((X(t), y - 0.16), (X(t), y + 0.16), color="accent", width=2.4)
    y = rows[1]
    head(c, X(410), y + 0.10, "first pain", pos="right")
    say(c, X(410), y - 0.10, "answer at 378", pos="right", color="accent")
    y = rows[2]
    c.circle((X(900), y), 0.05, fill="white", color="ink", width=1.2)
    head(c, X(40), y + 0.10, "second pain", pos="right")
    say(c, X(40), y - 0.10, "at the cord 900", pos="right")
    say(c, X(1110), y + 0.26, "answer at 1,148", color="accent")
