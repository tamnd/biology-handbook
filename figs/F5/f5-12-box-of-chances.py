"""F5, Chapter 12, fig:f5-12-box-of-chances. A count drawn as a flow and as steps by chance."""

import math

from _f5_12 import CODE, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(0.95), 2.75)


def hop(c, x0, x1, y, up):
    """A curved arrow over (up) or under the row of circles."""
    s = 1 if up else -1
    pts = [(x0 + (x1 - x0) * k / 24, y + s * (0.17 + 0.2 * math.sin(math.pi * k / 24))) for k in range(25)]
    c.path(pts, color="accent" if up else "ink", width=1.1, arrow="->")


@figure("f5-12-box-of-chances", size=SIZE, aspect="equal",
        alt="Panel a, a flow: a box, the number of messages, with an arrow in marked k and an arrow out marked g n. Panel b, chance steps: five circles with the numbers 2 to 6. Arrows up are marked k d t. Arrows back are marked 3 g d t to 6 g d t.")
def box_of_chances(c):
    wid, hei = sheet(c, *SIZE)
    x, y = wid / 2, 2.1
    words(c, 0.02, 2.5, "(a) a flow", pos="right")
    c.rounded_rect(x - 0.85, y - 0.2, x + 0.85, y + 0.2, 0.09, fill=tint("ink", 0.94), color="ink", width=1.0)
    words(c, x, y, "number of messages")
    c.segment((x - 1.75, y), (x - 0.88, y), color="accent", width=1.3, arrow="->")
    c.segment((x + 0.88, y), (x + 1.75, y), color="ink", width=1.3, arrow="->")
    c.label((x - 1.32, y + 0.14), "k", pos="center", gap=0)
    c.label((x + 1.32, y + 0.14), "g\\,n", pos="center", gap=0)
    words(c, 0.02, 1.5, "(b) chance steps", pos="right")
    y, step = 0.68, 0.98
    xs = [x + (k - 2) * step for k in range(5)]
    for k, q in enumerate(xs):
        c.circle((q, y), 0.17, fill="white", color="ink", width=1.0)
        c.label((q, y), str(k + 2), pos="center", gap=0)
        if k < 4:
            hop(c, q + 0.08, xs[k + 1] - 0.08, y, True)
            hop(c, xs[k + 1] - 0.08, q + 0.08, y, False)
            c.label((q + step / 2, y + 0.5), "k\\,dt", pos="center", gap=0)
            c.label((q + step / 2, y - 0.52), f"{k + 3}\\,g\\,dt", pos="center", gap=0)
