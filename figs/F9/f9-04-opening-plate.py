"""F9, Chapter 4, fig:f9-04-opening-plate. Flos Pavonis, redrawn in simple outline after plate 45 of Merian, 1705."""

import math

from _f9_04 import CODE, turn, w  # noqa: F401
from bhb.figlib import figure

H = 3.58
K = H / 1790          # inches for one step of the coordinates: the sheet is about 1790 steps high
GREEN, LEAF = "#3F6B3A", "#DCE8D2"
RED, YELLOW, ORANGE = "#B5341C", "#F3D489", "#E39A4B"
BROWN = "#8A4B32"

BUDS = [(600, 85, 20), (627, 95, 20), (655, 97, 20), (573, 103, 20), (503, 107, 22), (545, 132, 22), (645, 135, 22),
        (692, 146, 22), (447, 164, 24), (490, 148, 22), (504, 184, 24), (740, 170, 26), (428, 246, 26), (638, 222, 24),
        (712, 241, 26), (465, 280, 26), (522, 279, 24), (588, 294, 26), (686, 275, 26), (383, 297, 30), (810, 250, 30),
        (830, 345, 30), (780, 383, 28), (671, 328, 26), (591, 352, 26), (533, 382, 28), (447, 396, 30), (653, 396, 26),
        (508, 437, 28), (330, 435, 34)]
STEM = [(990, 1790), (1012, 1640), (1010, 1480), (960, 1290), (870, 1080), (780, 930), (690, 740), (640, 600),
        (620, 430), (605, 250), (600, 100)]


def p(x, y):
    return (0.24 + K * x, H - 0.02 - K * (y - 40))


def ps(pts):
    return [p(*q) for q in pts]


def leaflet(c, x, y, ln, deg, fill=LEAF):
    pts = turn([(0, 0), (0.3, 0.2), (0.72, 0.22), (1, 0), (0.72, -0.22), (0.3, -0.2)], x, y, ln, deg)
    c.spline(ps(pts), color=GREEN, width=0.4, closed=True, fill=fill)


def pinna(c, p0, p1, n=8, ln=56):
    """One branch of the leaf with n pairs of leaflets. Angles in the coordinates of the sheet, y down."""
    c.segment(p(*p0), p(*p1), color=GREEN, width=0.6)
    a = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
    for k in range(n):
        t = (k + 0.7) / n
        x, y = p0[0] + t * (p1[0] - p0[0]), p0[1] + t * (p1[1] - p0[1])
        size = ln * (0.8 + 0.35 * math.sin(math.pi * t))
        for s in (1, -1):
            leaflet(c, x, y, size, a + 62 * s)
    leaflet(c, p1[0], p1[1], ln * 0.8, a)


def flower(c, x, y, stamens, r=62, skip=()):
    """Five petals with red edges round (x, y), and long red stamens that end at the points given."""
    for sx, sy in stamens:
        mx, my = (x + sx) / 2, (y + sy) / 2 - 18
        c.spline(ps([(x, y), (mx, my), (sx, sy)]), color=RED, width=0.7)
        c.circle(p(sx, sy), 7 * K, color=RED, width=0.5, fill=YELLOW)
    for k in range(5):
        if k in skip:
            continue
        a = -90 + 72 * k + 12
        pts = turn([(0, 0), (0.3, 0.12), (0.62, 0.4), (0.98, 0.34), (1.1, 0.0), (0.96, -0.36), (0.6, -0.4),
                    (0.3, -0.12)], x, y, r, a)
        c.spline(ps(pts), color=RED, width=0.75, closed=True, fill=YELLOW)
        c.spline(ps(turn([(0.18, 0), (0.5, 0.04), (0.82, 0)], x, y, r, a)), color=RED, width=0.5)


def pod(c, p0, p1, wide=36):
    a = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
    ln = math.dist(p0, p1)
    out = [(0, 0), (0.1, 0.09), (0.5, 0.115), (0.86, 0.105), (1, 0.02), (0.9, -0.09), (0.5, -0.1), (0.1, -0.05)]
    k = wide / 36
    c.spline(ps(turn([(u, v * k) for u, v in out], p0[0], p0[1], ln, a)), color=BROWN, width=0.8, closed=True,
             fill="#EBD9C4")
    for j in range(6):
        c.circle(p(*turn([(0.2 + 0.13 * j, 0.005)], p0[0], p0[1], ln, a)[0]), 9 * K, color=BROWN, width=0.4,
                 fill="#D9BC9C")


def moth(c):
    grey, dark = "#C9C6C0", "#5B5852"
    c.spline(ps([(1000, 392), (985, 330), (962, 170), (985, 120), (1035, 165), (1062, 260), (1052, 385)]), color=dark,
             width=0.8, closed=True, fill=grey)
    c.spline(ps([(1052, 385), (1060, 290), (1105, 210), (1140, 250), (1120, 330), (1072, 392)]), color=dark, width=0.7,
             closed=True, fill="#E7D3B2")
    c.spline(ps([(1018, 408), (1100, 420), (1210, 470), (1242, 545), (1190, 560), (1100, 505), (1030, 440)]),
             color=dark, width=0.8, closed=True, fill=grey)
    for a, b in (((985, 180), (1050, 200)), ((978, 260), (1058, 280)), ((1120, 432), (1090, 495)),
                 ((1180, 460), (1150, 535))):
        c.segment(p(*a), p(*b), color=dark, width=0.5)
    c.spline(ps([(955, 412), (975, 396), (1040, 384), (1110, 358), (1162, 318), (1130, 372), (1060, 412),
                 (985, 426)]), color=dark, width=0.8, closed=True, fill="#B9B3A8")
    for x, y in ((1062, 388), (1092, 376), (1120, 360)):
        c.circle(p(x, y), 9 * K, color=dark, width=0.4, fill=ORANGE)
    c.point(p(968, 409), color="ink", r=0.7)
    c.spline(ps([(956, 414), (930, 462), (890, 480), (850, 470), (800, 478)]), color=dark, width=0.7)
    c.spline(ps([(962, 402), (940, 370), (910, 352)]), color=dark, width=0.5)


def caterpillar(c):
    """A smooth body with rings, on the right side of the stem, and a small horn at the tail."""
    mid = [(752, 806), (776, 850), (800, 905), (826, 965), (852, 1030), (882, 1094), (912, 1146)]
    half = [20, 28, 30, 31, 31, 29, 20]
    left, right = [], []
    for k, (x, y) in enumerate(mid):
        a, b = mid[max(k - 1, 0)], mid[min(k + 1, len(mid) - 1)]
        n = math.dist(a, b)
        dx, dy = (b[1] - a[1]) / n * half[k], -(b[0] - a[0]) / n * half[k]
        left.append((x - dx, y - dy))
        right.append((x + dx, y + dy))
    c.segment(p(908, 1130), p(962, 1128), color=GREEN, width=1.2)
    c.spline(ps(left + [(922, 1168)] + right[::-1] + [(740, 786)]), color=GREEN, width=0.9, closed=True,
             fill="#9CC48E")
    for k in range(1, len(mid) - 1):
        (x0, y0), (x1, y1) = left[k], right[k]
        c.spline(ps([(x0, y0), ((x0 + x1) / 2 + 3, (y0 + y1) / 2 + 9), (x1, y1)]), color=GREEN, width=0.6)
    c.point(p(748, 802), color="ink", r=0.8)


def pupa(c):
    c.spline(ps([(500, 1236), (545, 1208), (620, 1200), (690, 1214), (722, 1236), (690, 1258), (620, 1268),
                 (545, 1262)]), color=BROWN, width=0.8, closed=True, fill="#B87A5B")
    for x in (560, 590, 620):
        c.spline(ps([(x, 1206), (x + 9, 1235), (x, 1264)]), color=BROWN, width=0.6)


@figure("f9-04-opening-plate", size=(w(0.55), 3.6), aspect="equal", alt="A flowering shrub in outline with a spike of round buds, four yellow and red flowers with long "
             "stamens, a leaf of many leaflets and three flat pods. A green caterpillar climbs the stem, a brown "
             "pupa lies on a leaf, and a grey moth drinks from a flower. At the foot stand Flos Pavonis and P. "
             "Sluyter.")
def opening_plate(c):
    c.view(0, w(0.55), 0, 3.6)
    # the leaf of many leaflets, behind the stem
    c.spline(ps([(1006, 1440), (900, 1360), (800, 1318), (640, 1290), (420, 1300), (200, 1330)]), color=GREEN, width=1.0)
    for a, b in (((820, 1326), (790, 1620)), ((690, 1296), (630, 1600)),
                 ((540, 1292), (460, 1570)), ((380, 1302), (290, 1520)), ((560, 1290), (470, 1040)),
                 ((400, 1300), (300, 1090)), ((250, 1322), (160, 1150)), ((200, 1330), (90, 1420))):
        pinna(c, a, b)
    # the stalks of the buds, the stem, the pods
    for x, y, _ in BUDS:
        foot = min(y + 130, 600)
        i = min(range(len(STEM) - 1), key=lambda k: abs(STEM[k][1] - foot))
        c.spline(ps([STEM[i], ((STEM[i][0] + 2 * x) / 3, (STEM[i][1] + 2 * y) / 3 + 12), (x, y)]), color=GREEN,
                 width=0.5)
    for a, b in (((660, 650), (310, 640)), ((665, 670), (520, 700)), ((640, 560), (780, 480)), ((740, 850), (975, 770)),
                 ((895, 1130), (1040, 945)), ((900, 1150), (1030, 1090)), ((950, 1270), (905, 1360))):
        c.spline(ps([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 14), b]), color=GREEN, width=0.7)
    c.spline(ps(STEM), color=GREEN, width=2.0)
    pod(c, (1040, 945), (1262, 1096))
    pod(c, (1030, 1090), (1200, 1340))
    pod(c, (905, 1360), (1000, 1620))
    for x, y, r in BUDS:
        c.circle(p(x, y), r * K, color=RED, width=0.6, fill=ORANGE if y < 330 else YELLOW)
    flower(c, 310, 640, [(60, 715), (70, 745), (95, 765), (125, 778)], skip=(3,))
    flower(c, 530, 705, [(425, 840), (468, 878), (515, 900), (590, 895), (618, 818)])
    flower(c, 780, 480, [(800, 735), (862, 722), (900, 708), (935, 670)])
    flower(c, 985, 765, [(1090, 912), (1135, 915), (1150, 870), (1160, 828)])
    caterpillar(c)
    pupa(c)
    moth(c)
    c.text(p(330, 1745), "\\strut \\textit{Flos Pavonis}", pos="center", size="footnotesize", color="ink")
    c.text(p(740, 1745), "\\strut P. Sluyter", pos="center", size="footnotesize", color="mutedtext")
