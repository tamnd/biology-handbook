"""G2, Chapter 6, fig:g2-06-opening-plate. One strand of the DNA of adenovirus 2 with the message for hexon.

The loops are drawn with their lengths. The message pairs at the map units 16.6, 19.6 and 26.6 (the three pieces of the
leader, Chow and Broker 1978) and from 51.7 to 61.3 (Berget, Moore and Sharp 1977); one unit is 1/100 of the DNA."""

import numpy as np
from _g2_06 import CODE, DNA1, RNA, inch, ring_loop  # noqa: F401
from bhb.figlib import BACK, figure, tint

UNIT = 0.152  # inches for one unit of the map
LOOPS = [19.6 - 16.6, 26.6 - 19.6, 51.7 - 26.6]
BODY = 61.3 - 51.7


@figure(
    "g2-06-opening-plate",
    size=(5.29, 3.35),
    alt=(
        "A thin blue thread runs from the left to the right over a pale round field. It makes three round loops, a small one, a middle "
        "one and a large one, with the letters A, B and C. A short orange thread lies on the blue one at the foot of "
        "the loops and bridges each of them. To the right of loop C the orange thread lies on the blue one for a long "
        "way, and there the two make a thick line. At its right end the orange thread leaves the blue one. The DNA has its 3' end at the left and the message has its 5' end there. A bar at "
        "the lower left shows the length of 1,000 bases."
    ))
def opening_plate(c):
    inch(c)
    c.rounded_rect(0, 0, 5.25, 3.3, 0.35, fill=tint("muted", 0.9), color="muted", width=0.8, layer=BACK)
    mid, r0 = np.array([1.45, 1.3]), 0.4  # the pieces of the leader lie on a small arch, so that the loops stand apart

    def at(a, r=r0):
        return mid + r * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])

    pieces, gap, a = (28, 30, 52), 10, 178.0
    c.spline([(0.14, 2.2), (0.35, 1.9), (0.6, 1.95), (0.8, 1.55), (0.88, 1.22), (0.98, 1.08), at(a) + (-0.015, -0.12), at(a)], color=DNA1, width=1.3)
    start = a
    for k, (units, piece) in enumerate(zip(LOOPS, pieces, strict=True)):
        c.path([at(t) for t in np.linspace(a, a - piece, 8)], color=DNA1, width=1.3)
        a -= piece
        c.spline(ring_loop(at(a), at(a - gap), units * UNIT, seed=k + 3, wave=0.04), color=DNA1, width=1.3)
        r = units * UNIT / (2 * np.pi)
        c.text(at(a - gap / 2, r0 + (2 * r + 0.13 if k < 2 else r)), "ABC"[k])
        a -= gap
    # the body: from the last foot down and to the right
    n, long = 60, BODY * UNIT
    way = [at(a)]
    turn0 = a - 90
    for k in range(n):
        t = np.radians(turn0 + (4 - turn0) * min(1, 1.6 * k / n) + (10 * np.sin(5 * k / n)))
        way.append(way[-1] + long / n * np.array([np.cos(t), np.sin(t)]))
    way = np.array(way)
    d = np.gradient(way, axis=0)
    norm = np.stack([-d[:, 1], d[:, 0]], axis=1) / np.linalg.norm(d, axis=1)[:, None]
    c.path(list(way), color=DNA1, width=1.3)
    e = way[-1]
    c.spline([e, e + (0.18, 0.1), e + (0.42, 0.02), e + (0.75, 0.3), (5.12, 1.5)], color=DNA1, width=1.3)
    # the message lies on the thread, on the inner side; it is one piece, and it does not go into the loops
    off = 0.04
    low = [at(t, r0 - off) for t in np.linspace(start, a, 40)] + list(way - off * norm)[1:]
    c.path(low, color=RNA, width=2.0)
    b = low[0]
    c.spline([b, b + (0.02, -0.13), b + (0.12, -0.2)], color=RNA, width=2.0)
    c.text(b + (0.12, -0.2), r"$5'$", pos="right", gap=2)
    z = low[-1]
    c.spline([z, z + (0.12, -0.08), z + (0.05, -0.24), z + (0.2, -0.34)], color=RNA, width=2.0)
    c.text(z + (0.2, -0.34), r"$3'$", pos="right")
    c.text((0.14, 2.2), r"$3'$", pos="above", gap=2)
    c.text((5.1, 1.5), r"$5'$", pos="above", gap=3)
    c.text((0.62, 2.2), "DNA")
    c.text(way[42] + (0, -0.22), "message")
    kb = UNIT * 100 / 36
    c.segment((0.35, 0.3), (0.35 + kb, 0.3), width=2.0)
    c.text((0.35 + kb + 0.08, 0.3), "1,000 bases", pos="right", gap=0)
