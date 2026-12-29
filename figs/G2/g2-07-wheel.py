"""G2, Chapter 7, fig:g2-07-wheel. The standard code as a wheel, drawn from the table of the helper."""

import math

from _g2_07 import BASE, CODE, GO, NAME, TABLE, inch, lines  # noqa: F401
from bhb.figlib import BACK, figure, tint

R = (0.0, 0.4, 0.88, 1.5)  # the borders of the rings, from the centre outward
OTHER = ("AGA", "AGG", "AUA", "UGA")  # the words with another meaning in human mitochondria
ORDER = "UCAG"


def at(r, turn):
    """The point at the distance r and at the share `turn` of a full turn, clockwise from the top."""
    a = math.pi / 2 - 2 * math.pi * turn
    return r * math.cos(a), r * math.sin(a)


def sector(c, r0, r1, t0, t1, **kw):
    n = max(3, int((t1 - t0) * 120))
    ts = [t0 + (t1 - t0) * k / n for k in range(n + 1)]
    c.path([at(r1, t) for t in ts] + [at(r0, t) for t in reversed(ts)], closed=True, **kw)


@figure(
    "g2-07-wheel",
    size=(5.29, 3.6),
    alt=(
        "A wheel with three rings of letters around a centre. The inner ring has U at the upper right, then clockwise C, A "
        "and G. The second ring has four letters U, C, A, G in each quarter, and the third has sixteen in each quarter. "
        "Outside stand the twenty amino acids and the word stop at UAA, UAG and UGA. AUG has a green mark for start. Four "
        "words have a small red ring: AGA, AGG, AUA and UGA."
    ))
def wheel(c):
    inch(c)
    for ring in (1, 2, 3):
        n = 4**ring
        for k in range(n):
            letter = ORDER[k % 4]
            sector(c, R[ring - 1], R[ring], k / n, (k + 1) / n, fill=BASE[letter], color="white", width=0.8, layer=BACK)
            r = (0.235, 0.66, 1.37)[ring - 1]
            c.text(at(r, (k + 0.5) / n), r"\smash{" + letter + r"}\vphantom{H}")
    for ring, n in ((1, 4), (2, 16)):
        for k in range(n):
            c.segment(at(R[ring - 1], k / n), at(R[3], k / n), color="ink", width=0.9 if ring == 1 else 0.5)
    for r in R[1:]:
        c.circle((0, 0), r, color="ink", width=0.9)
    words = [a + b + d for a in ORDER for b in ORDER for d in ORDER]
    k = 0
    while k < 64:
        n = 1
        while k + n < 64 and TABLE[words[k + n]] == TABLE[words[k]] and (k + n) % 16:
            n += 1
        t0, t1 = (k + 0.08) / 64, (k + n - 0.08) / 64
        mid = (t0 + t1) / 2
        aa = TABLE[words[k]]
        colour = "series5" if aa == "*" else "ink"
        c.path([at(1.545, t0 + (t1 - t0) * i / 24) for i in range(25)], color=colour, width=1.8)
        x, y = at(1.575, mid)
        u, v = at(1.0, mid)
        c.text((x + 0.14 * u, y + 0.1 * v), r"\smash{" + NAME[aa] + r"}\vphantom{H}", color=colour)
        k += n
    for w in OTHER:
        c.circle(at(1.37, (words.index(w) + 0.5) / 64), 0.068, color="series5", width=1.3)
    c.circle(at(1.23, (words.index("AUG") + 0.5) / 64), 0.045, fill=GO, color=GO)
    # the marks
    x = -2.85
    c.circle((x, 1.45), 0.045, fill=GO, color=GO)
    c.text((x + 0.1, 1.45), "start", pos="right")
    c.circle((x, -1.1), 0.068, color="series5", width=1.3)
    lines(c, (x + 0.1, -1.28), "another|meaning in|mitochondria", pos="right", align="left")
