"""A2, Chapter 16, fig:a2-16-glucose-source (section 4). Where the glucose of the blood comes from after 14, 22 and 42 hours without food."""

from _a2_16 import PALE, Plot, say, w
from bhb.figlib import figure, tint

W, H = w(0.86), 2.7
DATA = [("14", 47), ("22", 67), ("42", 93)]


@figure("a2-16-glucose-source", size=(W, H), aspect="equal",
        alt="Three upright bars of the same height for 14, 22 and 42 hours after the last meal. Each bar is all glucose that enters the blood. The lower red part is "
            "newly made glucose: 47, 67 and 93 in 100. The upper grey part comes from glycogen: 53, 33 and 7 in 100.")
def source(c):
    c.view(0, W, 0, H)
    q = Plot(c, (0.48, 0.52, 3.10, H - 0.32), (0, 3), (0, 100))
    q.frame(yt=(0, 50, 100), xname="hours after the last meal", yname="share of the glucose, in 100", xdown=0.38)
    for i, (h, v) in enumerate(DATA):
        a, b = q.at(i + 0.18, 0), q.at(i + 0.82, v)
        t = q.at(i + 0.82, 100)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint("energy", 0.55), color="ink", width=0.7)
        c.polygon([(a[0], b[1]), b, t, (a[0], t[1])], fill=PALE, color="ink", width=0.7)
        x = (a[0] + b[0]) / 2
        say(c, x, a[1] - 0.14, h)
        say(c, x, (a[1] + b[1]) / 2, str(v))
        if v < 90:
            say(c, x, (b[1] + t[1]) / 2, str(100 - v))
        else:
            say(c, t[0] + 0.06, (b[1] + t[1]) / 2, "7", pos="right")
    x = 3.32
    for y, fill, words in ((1.72, PALE, ("from glycogen",)), (1.02, tint("energy", 0.55), ("newly made",))):
        c.polygon([(x, y - 0.08), (x + 0.2, y - 0.08), (x + 0.2, y + 0.08), (x, y + 0.08)], fill=fill, color="ink", width=0.7)
        for k, t in enumerate(words):
            say(c, x + 0.25, y - 0.17 * k, t, pos="right")
