"""F6, Chapter 12, fig:f6-12-snails (03-agents-that-walk-and-eat.md). The glass after one day, and the green share for 200 hours."""

from _f6_12 import ALGA, GLASS, JUMP, SNAILS, TRACK, WALK, head, say, snail, square, w
from bhb.figlib import figure

W, H = w(1), 3.00
S, X0, Y0 = 0.117, 0.08, 0.34


def mid(r, k):
    return X0 + (k + 0.5) * S, Y0 + (19 - r + 0.5) * S


@figure("f6-12-snails", size=(W, H), aspect="equal",
        alt="Left, a glass of twenty by twenty squares after 24 hours. Most are green, the bare ones lie in short"
            " crooked bands, and a line shows the way of one snail in a corner. Right, the green share from hour "
            "0 to 200. The line for jumping falls from 1 to about 0.5, the line for walking stays near 0.6 to "
            "0.7.")
def snails(c):
    c.view(0, W, 0, H)
    for r, text in enumerate(GLASS):
        for k, ch in enumerate(text):
            square(c, X0 + k * S, Y0 + (19 - r) * S, S, fill=ALGA if ch == "g" else "white", color="light", width=0.3)
    a, b = X0 + 20 * S, Y0 + 20 * S
    c.polygon([(X0, Y0), (a, Y0), (a, b), (X0, b)], color="ink", width=1.2)
    c.path([mid(*p) for p in TRACK], color="accent", width=1.6)
    for i, (r, k) in enumerate(SNAILS):
        x, y = mid(r, k)
        snail(c, x, y - 0.015, 0.21, (0, 180, 90, -90)[(i * 7 + i // 3) % 4] if i else 90, k=0.55)
    head(c, X0, 2.84, "the glass after 24 hours", pos="right")
    ox, oy, wx, hy = 3.06, 0.60, 2.06, 1.94
    X = lambda h: ox + wx * h / 200
    Y = lambda v: oy + hy * v
    c.arrow((ox, oy), (ox + wx + 0.12, oy), width=0.9)
    c.arrow((ox, oy), (ox, oy + hy + 0.12), width=0.9)
    for h in (0, 100, 200):
        c.segment((X(h), oy), (X(h), oy - 0.05), width=0.8)
        say(c, X(h), oy - 0.15, str(h))
    for v, t in ((0, "0"), (0.5, "0.5"), (1, "1")):
        c.segment((ox, Y(v)), (ox - 0.05, Y(v)), width=0.8)
        say(c, ox - 0.07, Y(v), t, pos="left")
    say(c, X(100), 0.18, "hours")
    head(c, ox - 0.24, 2.84, "green share", pos="right")
    c.path([(X(2 * i), Y(v)) for i, v in enumerate(JUMP)], color="ink", width=1.2)
    c.path([(X(2 * i), Y(v)) for i, v in enumerate(WALK)], color="accent", width=1.6)
    say(c, X(120), Y(0.76), "walk", color="accent")
    say(c, X(120), Y(0.36), "jump")
