"""B1, Chapter 10, fig:b1-10-cut-strip (section 1). A strand of RNA, cut after each G, spread on paper and seen on a film."""

import numpy as np

from _b1_10 import SHADE, say, tt, w
from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 2.95
STRAND = "GUGCCAGCAGCCGCGGUAAUACGGAGG"
MARK = "UAAUACG"
SX, SY = (0.46, 2.36), (0.20, 1.06)
# (place, length) of the bars; the first is the marked piece. The places are drawn freely.
SPOTS = [(1.78, 0.36, 7), (0.66, 0.90, 1), (0.92, 0.82, 2), (0.80, 0.60, 2), (1.12, 0.62, 3), (1.30, 0.86, 3), (1.06, 0.36, 4), (1.42, 0.50, 5), (1.62, 0.72, 5), (2.02, 0.62, 8), (2.14, 0.86, 6), (1.36, 0.28, 6)]


def pieces():
    out, now = [], ""
    for q in STRAND:
        now += q
        if q == "G":
            out.append(now)
            now = ""
    assert not now and len(out) == 11 and MARK in out
    return out


@figure("b1-10-cut-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="A strip of four panels. Panel a: a strand of RNA with the letters GUGCCAGCAGCCGCGGUAAUACGGAGG in one line. Panel b: the same letters with a gap after each G, so that "
            "eleven pieces lie in two rows, and the piece UAAUACG is marked. Panel c: a sheet of paper with two arrows, one to the right and one upward, and small bars of different "
            "length spread over it. Panel d: a film with dark spots, and the spot of UAAUACG marked with a ring.")
def strip(a, b, c, d):
    for p in (a, b):
        p.view(0, 2.52, 0, 0.80)
    for p in (c, d):
        p.view(0, 2.52, 0, 1.12)
    step = 0.088
    x0 = 1.26 - step * (len(STRAND) - 1) / 2
    a.segment((x0 - 0.06, 0.29), (x0 + step * (len(STRAND) - 1) + 0.06, 0.29), color="ink", width=1.6)
    for k, q in enumerate(STRAND):
        tt(a, x0 + step * k, 0.42, q)
    a.caption = "a stretch of the strand"

    row = pieces()
    for y, part in ((0.58, row[:6]), (0.20, row[6:])):
        s, gap = 0.092, 0.15
        long = sum(s * len(q) for q in part) + gap * (len(part) - 1)
        x = 1.26 - long / 2
        for q in part:
            if q == MARK:
                b.rounded_rect(x - 0.04, y - 0.12, x + s * len(q) + 0.04, y + 0.10, 0.03, fill=SHADE, color=None)
            b.segment((x, y - 0.12), (x + s * len(q), y - 0.12), color="accent" if q == MARK else "ink", width=1.6)
            for k, r in enumerate(q):
                tt(b, x + s * (k + 0.5), y, r)
            x += s * len(q) + gap
    b.caption = "cut after each G"

    c.polygon([(SX[0], SY[0]), (SX[1], SY[0]), (SX[1], SY[1]), (SX[0], SY[1])], fill="white", color="ink", width=0.9)
    for k, (x, y, n) in enumerate(SPOTS):
        c.segment((x - 0.021 * n, y), (x + 0.021 * n, y), color="accent" if k == 0 else "ink", width=2.2)
    c.arrow((SX[0] + 0.02, 0.09), (SX[1] - 0.5, 0.09), color="ink", width=1.4)
    c.arrow((0.35, SY[0]), (0.35, SY[1] - 0.06), color="ink", width=1.4)
    say(c, SX[1] - 0.42, 0.09, "first", pos="right")
    say(c, 0.31, 0.62, "then", pos="left")
    c.caption = "pulled along two sides of a sheet"

    d.polygon([(SX[0], SY[0]), (SX[1], SY[0]), (SX[1], SY[1]), (SX[0], SY[1])], fill=tint("muted", 0.82), color="ink", width=0.9)
    for x, y, n in SPOTS:
        d.circle((x, y), 0.028 + 0.005 * n, fill=tint("ink", 0.15), color=None)
    x, y, n = SPOTS[0]
    d.circle((x, y), 0.105, color="accent", width=1.8)
    d.path([np.array([x - 0.02, y - 0.105]), (x - 0.055, 0.145)], color="accent", width=0.8)
    say(d, x - 0.10, 0.045, r"\texttt{" + MARK + "}", color="accent")
    d.caption = "a film shows where they lie"
