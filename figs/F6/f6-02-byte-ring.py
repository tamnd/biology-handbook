"""F6, Chapter 2, fig:f6-02-byte-ring. The numbers of a byte in a ring, and the spot of examples/F6/c02pixels."""

import math

from _f6_02 import CODE, code, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(0.95), 2.75)
FIRST, SECOND = 200, 100
SUM = (FIRST + SECOND) % 256
assert SUM == 44


def grey(v):
    return "#%02X%02X%02X" % (v, v, v)


@figure("f6-02-byte-ring", size=SIZE, aspect="equal",
        alt="Left, a ring like the face of a clock with marks from 0 to 255, where 255 stands right beside 0. An arc"
            " starts at 200, goes 100 steps clockwise past the 0 at the top, and ends at 44. Right, three grey squares:"
            " a bright one with 200, a middle one with 100, and an almost black one with 44, joined by a plus sign and"
            " an equals sign.")
def ring(c):
    sheet(c, *SIZE)
    cx, cy, r = 1.35, 1.25, 0.84

    def at(v, rr):
        t = math.pi / 2 - math.tau * v / 256
        return cx + rr * math.cos(t), cy + rr * math.sin(t)
    c.circle((cx, cy), r, fill=tint("ink", 0.96), color="ink", width=1.2)
    for v in range(0, 256, 4):
        c.segment(at(v, r), at(v, r - (0.1 if v % 32 == 0 else 0.05)), width=0.7)
    walk = [at(FIRST + i, 0.6) for i in range(SECOND + 1)]
    c.path(walk, color="accent", width=2.0, arrow="->")
    c.circle(walk[0], 0.045, fill="accent", color=None)
    words(c, cx, cy + 0.02, "+ 100", color="accent")
    for v in (0, 64, 128, FIRST, SUM):
        x, y = at(v, r + (0.17 if v in (0, 128) else 0.22))
        words(c, x + (0.06 if v == 0 else 0), y, str(v), color="accent" if v in (FIRST, SUM) else "ink")
    x, y = at(248, r + 0.17)
    words(c, x - 0.09, y, "255")
    c.segment(at(255, r + 0.02), at(255, r - 0.1), width=0.7)
    y, s = 1.05, 0.52
    for x, v, sign in ((2.72, FIRST, "+"), (3.52, SECOND, "="), (4.32, SUM, "")):
        c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=grey(v), color="ink", width=1.0)
        words(c, x + s / 2, y - 0.17, str(v), color="accent" if v == SUM else "ink")
        if sign:
            words(c, x + s + 0.14, y + s / 2, "$%s$" % sign, size="large")
    words(c, 2.98, y + s + 0.2, "picture 1")
    words(c, 3.78, y + s + 0.2, "picture 2")
    words(c, 4.58, y + s + 0.2, "the sum")
