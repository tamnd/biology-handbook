"""P1, Chapter 4, fig:p1-04-dome (section 2). The shoot tip of coleus cut lengthwise, drawn after a micrograph (D. T. House, see the caption)."""

import numpy as np

from _p1_04 import LEAF, YOUNG, lead, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.86
S = 0.00432


def P(pts):
    """Points of the micrograph (960 by 709 pixels, y down), placed on the page."""
    p = np.asarray(pts, float)
    return np.stack([p[..., 0] * S + 0.01, (690 - p[..., 1]) * S], axis=-1)


def cells(c, poly, step, rs, fill, width=0.45):
    """Cells as a bent brick wall inside the outline."""
    x0, x1, y0, y1 = sh.box(poly)
    j = 0
    y = y0
    while y < y1:
        for x in np.arange(x0 + (j % 2) * step / 2, x1, step):
            o = (x + rs.uniform(-0.05, 0.05) * step, y + rs.uniform(-0.05, 0.05) * step)
            cell = sh.place(sh.blob(step * 0.50, step * 0.45, 0.05, rs, n=16, power=4.5), o)
            if sh.inside(poly, cell).all():
                c.polygon(cell, fill=fill, color="ink", width=width)
        y += step * 0.88
        j += 1


@figure("p1-04-dome", size=(W, H), aspect="equal",
        alt="A lengthwise cut through a shoot tip. In the middle a low dome of small cells. A young leaf rises on each side of it, taller than the dome and curved inwards. "
            "Farther out an older leaf rises on each side. In the angle between the right older leaf and the stem sits a second, smaller dome, the bud. "
            "Dark strands of young vascular tissue run from the leaves down into the stem. A bar shows 0.2 millimetres. The labels name the dome, the young "
            "leaf, the older leaf, the bud and the young strand.")
def tip(c):
    c.view(0, W, 0, H)
    rs = np.random.RandomState(7)
    pale = tint("plastid", 0.90)
    mid = tint("plastid", 0.70)
    # the older pair of leaves and the stem, one outline
    body = np.vstack([
        sh.spline([(5, 62), (25, 260), (48, 480), (90, 676)], 8),
        sh.spline([(870, 676), (900, 500), (930, 260), (950, 62)], 8),
        sh.spline([(682, 62), (668, 200), (648, 360), (634, 470), (652, 508), (640, 515), (622, 510), (616, 460), (612, 420), (590, 402), (572, 392)], 8),
        sh.spline([(520, 340), (505, 324), (486, 318), (467, 324), (450, 340)], 8),
        sh.spline([(398, 392), (372, 402), (354, 430), (350, 470), (344, 515), (330, 520), (326, 470), (322, 360), (318, 200), (305, 62)], 8)])
    c.polygon(P(body), fill=pale, color=None)
    cells(c, P(body), 0.112, rs, "white", width=0.35)
    c.polygon(P(body), fill=None, color="ink", width=1.0)
    dome = P(np.vstack([sh.spline([(440, 372), (447, 346), (464, 326), (486, 317), (508, 326), (524, 346), (532, 372)], 8), [(520, 384), (486, 388), (452, 384)]]))
    # strands of young vascular tissue
    for m, pts in ((1, [(112, 62), (130, 250), (152, 400), (205, 520), (290, 620), (302, 676)]), (1, [(870, 62), (846, 250), (812, 420), (740, 550), (676, 610), (656, 676)]),
                   (1, [(415, 330), (412, 400), (396, 470), (380, 540)]), (1, [(556, 330), (566, 400), (590, 460), (600, 530)])):
        p = sh.resample(P(sh.spline(pts, 10)), n=50)
        c.polygon(sh.tube(p, 0.075 if pts[0][1] < 100 else 0.05), fill=tint("series1", 0.5), color="ink", width=0.5)
    # the young leaves
    for pts in ([(424, 400), (418, 330), (428, 250), (446, 158), (458, 162), (462, 220), (452, 300), (438, 360), (440, 392)],
                [(548, 400), (534, 372), (532, 330), (520, 250), (514, 182), (522, 182), (548, 246), (580, 310), (586, 360), (572, 394)]):
        q = np.asarray(pts, float)
        if q[0][0] < 480:
            q = np.vstack([[(400, 396), (382, 350), (394, 300)], q[2:]])
        c.polygon(P(sh.spline(q, 8, closed=True)), fill=LEAF, color="ink", width=0.9)
    c.polygon(dome, fill=mid, color="ink", width=0.9)
    cells(c, dome, 0.047, rs, "white", width=0.35)
    knob = P(np.vstack([sh.spline([(612, 548), (612, 522), (630, 508), (650, 514), (658, 536), (650, 556)], 8)]))
    c.polygon(knob, fill=mid, color="ink", width=0.9)
    cells(c, knob, 0.045, rs, "white", width=0.35)
    # labels in the free space between and beside the leaves
    say(c, 1.80, 2.72, "young leaf")
    lead(c, (1.80, 2.61), P((444, 230)))
    say(c, 2.55, 2.42, "dome")
    lead(c, (2.40, 2.33), P((490, 345)))
    X = 4.24
    say(c, X, 1.95, "older leaf", pos="right")
    lead(c, (X, 1.95), P((890, 250)))
    say(c, X, 1.10, "strand", pos="right")
    lead(c, (X, 1.10), P((800, 440)))
    say(c, X, 0.55, "bud", pos="right")
    lead(c, (X, 0.55), P((644, 535)))
    c.path([(X + 0.06, 0.10), (X + 0.06 + 110 * S, 0.10)], color="ink", width=2.0)
    say(c, X + 0.06 + 55 * S, 0.25, "0.2 mm")
    _ = YOUNG
