"""F6, Chapter 2, fig:f6-02-tenth. One tenth between the marks of a ruler that is made of halves."""

from fractions import Fraction as Q

from _f6_02 import CODE, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 2.9)
TENTH = Q(1, 10)
A, B = Q(3, 32), Q(4, 32)
assert A < TENTH < B and Q(25, 256) < TENTH < Q(26, 256)


def ruler(c, x0, x1, y, lo, hi, n):
    """A ruler from lo to hi with n equal steps; gives the place of a number."""
    def at(q):
        return x0 + (x1 - x0) * float((q - lo) / (hi - lo))
    c.polygon([(x0 - 0.1, y - 0.3), (x1 + 0.1, y - 0.3), (x1 + 0.1, y), (x0 - 0.1, y)], fill=tint("ink", 0.95),
              color="ink", width=1.0)
    for i in range(n + 1):
        q = lo + (hi - lo) * Q(i, n)
        c.segment((at(q), y), (at(q), y - (0.17 if i % 4 == 0 else 0.11)), width=0.9)
    return at


@figure("f6-02-tenth", size=SIZE, aspect="equal",
        alt="Two rulers. The upper one runs from 0 to 0.25 with marks at each thirty-second. An arrow at 0.1 falls"
            " between the marks 3/32 and 4/32. The lower ruler shows the piece between these marks, enlarged, with marks"
            " at each 256th. The arrow at 0.1 again falls between two marks, and no mark is under it.")
def tenth(c):
    c.view(0, SIZE[0] - 0.12, 0, SIZE[1] - 0.12)
    x0, x1 = 0.3, 4.95
    up, low = 2.0, 0.72
    at = ruler(c, x0, x1, up, Q(0), Q(1, 4), 8)
    a, b = at(A), at(B)
    c.polygon([(a, up - 0.3), (b, up - 0.3), (x1, low), (x0, low)], fill=tint("accent", 0.93), color=None)
    c.polygon([(a, up - 0.3), (b, up - 0.3), (b, up), (a, up)], fill=tint("accent", 0.8), color=None)
    c.polygon([(x0 - 0.1, up - 0.3), (x1 + 0.1, up - 0.3), (x1 + 0.1, up), (x0 - 0.1, up)], color="ink", width=1.0)
    for i in range(9):
        q = Q(i, 32)
        c.segment((at(q), up), (at(q), up - (0.17 if i % 4 == 0 else 0.11)), width=0.9)
    for q, t in ((Q(0), "0"), (Q(1, 8), "$\\frac{4}{32}$"), (A, "$\\frac{3}{32}$"), (Q(1, 4), "$\\frac{8}{32}$")):
        words(c, at(q), up + 0.2, t)
    c.arrow((at(TENTH), up + 0.58), (at(TENTH), up + 0.02), color="accent", width=1.4)
    words(c, at(TENTH), up + 0.72, "0.1", color="accent")
    words(c, 0.02, up + 0.72, "(a) marks at each 1/32", pos="right")
    at = ruler(c, x0, x1, low, A, B, 8)
    c.arrow((at(TENTH), low + 0.42), (at(TENTH), low + 0.02), color="accent", width=1.4)
    words(c, at(TENTH) + 0.06, low + 0.24, "0.1", pos="right", color="accent")
    for q, t in ((A, "$\\frac{24}{256}$"), (Q(25, 256), "$\\frac{25}{256}$"), (Q(26, 256), "$\\frac{26}{256}$"),
                 (B, "$\\frac{32}{256}$")):
        words(c, at(q), low - 0.5, t)
    words(c, (at(Q(26, 256)) + x1) / 2, low - 0.5, "(b) marks at each 1/256")
