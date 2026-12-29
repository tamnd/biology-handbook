"""F9, Chapter 2, fig:f9-02-summary. The chapter in four pictures: the opening, the lungs, the ring, the net."""

import math

from _f9_02 import CODE, box, heart_rooms, net, w, words  # noqa: F401
from bhb.figlib import figure


def arc(x, y, rx, ry, a0, a1, n=40):
    return [(x + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)), y + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n)))
            for k in range(n + 1)]


@figure("f9-02-summary", size=(w(1), 3.55), panels=4, cols=2, aspect="equal",
        alt="Four panels. Panel a, Galen: a dashed red arrow goes through the wall between two rooms. Panel b, 1242: a"
            " red arrow goes up from the right side to the lungs and down to the left side. Panel c, 1628: a ring with"
            " a pump, a small gap with a question mark, and the words more in an hour than food in a day. Panel d, "
            "1661: a red and a dark vessel joined by a net.")
def summary(a, b, c, d):
    for p in (a, b, c, d):
        p.view(0, 7.8, 0, 4.5)
    r, l, _, _ = heart_rooms(a, x0=0.7, y0=0.7, high=2.6)
    a.segment((r, 2.4), (l - 0.5, 2.4), color="accent", width=1.8, dash="dashed")
    a.arrow((l - 0.5, 2.4), (l + 0.1, 2.4), color="accent", width=1.8)
    a.caption = "Galen: through the wall"
    r, l, _, _ = heart_rooms(b, x0=0.7, y0=0.25, high=2.3)
    box(b, 3.9, 3.95, 6.4, 0.8, ["lungs"], color="ink")
    b.arrow((r, 1.45), (r, 3.5), color="accent", width=2.0)
    b.arrow((l, 3.5), (l, 1.45), color="accent", width=2.0)
    b.caption = "1242: through the lungs"
    x, y, rx, ry = 3.9, 2.2, 3.0, 1.85
    c.path(arc(x, y, rx, ry, 180, 14), color="accent", width=2.4)
    c.path(arc(x, y, rx, ry, -14, -164), color="ink", width=2.4, arrow="->")
    c.circle((x - rx, y), 0.42, color="ink", width=1.4, fill="white")
    c.text((x + rx - 0.05, y), "?", pos="center", size="footnotesize", color="ink")
    words(c, x, y, ["more in an hour", "than food in a day"], color="ink")
    c.caption = "1628: the sum"
    d.segment((0.4, 2.2), (2.3, 2.2), color="accent", width=5.0)
    d.segment((5.5, 2.2), (7.0, 2.2), color="ink", width=5.0)
    d.arrow((6.8, 2.2), (7.5, 2.2), color="ink", width=2.4)
    for k in range(5):
        yy = 0.8 + 0.7 * k
        d.segment((2.3, 2.2), (2.75, yy), color="accent", width=1.4)
        d.segment((5.5, 2.2), (5.05, yy), color="ink", width=1.4)
    net(d, 2.75, 5.05, 0.8, 3.6, width=1.0)
    d.caption = "1661: the net"
