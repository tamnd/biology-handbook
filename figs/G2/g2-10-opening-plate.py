"""G2, Chapter 10, fig:g2-10-opening-plate (index.md). A cell with its nine repressors, and one of them on the DNA. A drawing, not to scale."""

import numpy as np

from _g2_10 import CELL, REP, REP_FILL, helix, inch, repressor
from bhb.figlib import BACK, MARK, figure, tint
from bhb.figlib.bio import shape as sh

W, H = 5.29, 3.0


@figure("g2-10-opening-plate", size=(W, H),
        alt="Left, a long cell with rounded ends, filled with one tangled grey line, its DNA, and nine small orange dots spread along it. A thin frame marks one dot. "
            "Right, the frame enlarged: a repressor with four parts sits on a stretch of DNA in front of three genes in a row, Z, Y and A.")
def plate(c):
    inch(c, W, H)
    mid = np.array([0.93, 1.50])
    turn = 68
    body = sh.place(sh.capsule(2.72, 1.12, 160), mid, turn)
    skin = sh.place(sh.capsule(2.60, 1.00, 160), mid, turn)
    c.path(body, closed=True, fill=tint("membrane", 0.55), color="ink", width=1.0, layer=BACK)
    c.path(skin, closed=True, fill=CELL, color="membrane", width=0.6, layer=BACK)
    region = sh.place(sh.capsule(2.25, 0.72, 80), mid, turn)
    line = sh.thread(region, sh.rng("plate", 10), 34.0, 0.05, turn=0.6)
    c.spline(line[::2], color=tint("muted", 0.35), width=0.8, layer=BACK)
    spots = []
    for p in line[::7]:
        if all(np.hypot(*(p - q)) > 0.33 for q in spots):
            spots.append(p)
    spots = spots[:9]
    assert len(spots) == 9, len(spots)
    for p in spots:
        c.circle(p, 0.042, fill=REP, color=REP, width=0.4, layer=MARK)
    p = max(spots, key=lambda q: q[0])
    f = 0.13
    x0, y0, x1, y1 = 2.08, 0.22, W - 0.04, 2.72
    c.path([(p[0] - f, p[1] - f), (p[0] + f, p[1] - f), (p[0] + f, p[1] + f), (p[0] - f, p[1] + f)], closed=True, color="ink", width=0.9, layer=MARK)
    c.segment((p[0] + f, p[1] + f), (x0, y1), color="muted", width=0.7)
    c.segment((p[0] + f, p[1] - f), (x0, y0), color="muted", width=0.7)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=1.0, fill="white", layer=BACK)
    y = 0.80
    for a, b, word in ((3.35, 4.17, "Z"), (4.24, 4.72, "Y"), (4.79, 5.17, "A")):
        c.rounded_rect(a, y - 0.27, b, y + 0.27, 0.05, fill=tint("wall", 0.72), color="muted", width=0.7, layer=BACK)
        c.text(((a + b) / 2, y - 0.41), r"\strut\textit{" + word + "}")
    helix(c, x0 + 0.03, x1 - 0.03, y, r=0.17, pitch=0.60)
    # four chains: one pair on the DNA, the other pair free, tied at the far end
    s = 2.7
    top = np.array([2.94, 2.00])
    for turn, fill in ((60, tint("series2", 0.65)), (-14, REP_FILL)):
        t = np.radians(turn)
        repressor(c, *(top - 0.40 * s * np.array([-np.sin(t), np.cos(t)])), s=s, turn=turn, fill=fill)
    c.circle(top + (0.03, 0.02), 0.13, fill=REP_FILL, color=REP, width=1.1)
