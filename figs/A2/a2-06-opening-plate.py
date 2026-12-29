"""A2, Chapter 6, fig:a2-06-opening-plate (index.md). A room of 1850, as we imagine it. The outlines of the two heads are the side view of the shared outlines of the volume. All other things are drawn by hand, with the lengths of an adult."""

import numpy as np

from _a2_06 import FAINT, GLOW, GREY, MID, PALE, SHADE, SKIN, WOOD, closed, fist, oval, tube, w
from _a2_body import outlines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45
S = 1 / 545                    # inches for one millimetre
COAT, CLOTH = tint("ink", 0.55), tint("accent", 0.70)
DARK = tint("ink", 0.72)


@figure("a2-06-opening-plate", size=(W, H), aspect="equal",
        alt="A room of 1850 in the evening. On the left a person sits in a high chair with closed eyes, one bare foot on a stool. Two thin wires lead from the toe to a coil on a "
            "table. The person holds a small lever in one hand, and a wire runs from it to the same table. On the table stands an instrument with a round scale and a long needle. "
            "An oil lamp burns beside it. A second person bends over the scale and holds a pencil and a sheet of paper.")
def opening_plate(c):
    c.view(0, W, 0, H)
    P = lambda *pts: np.array(pts, float) * S                       # noqa: E731
    shape = lambda *pts, n=8: closed(*P(*pts), n=n)                 # noqa: E731
    limb = lambda pts, wide: tube(P(*pts), np.asarray(wide) * S)    # noqa: E731
    floor = 70
    skin = outlines("surface/skin", "side")[0][0]

    def face(x, y, angle, mirror, collar):
        """Head and neck with the point (0, 1470) of the outline at (x, y), and its hair, ear, eye and mouth."""
        q = lambda *pts: sh.place(np.array(pts, float) - (0, 1470), (x * S, y * S), angle, S, mirror)      # noqa: E731
        a = np.roll(skin, -int(np.argmin(skin[:, 1])), axis=0)
        c.polygon(sh.spline(q(*[p for p in a if p[1] > 1432]), 4), fill=SKIN, color="ink", width=1.2)
        ends = sh.spline(q(a[a[:, 1] > 1432][0] + (0, 4), (-10, 1428), a[a[:, 1] > 1432][-1] + (0, 4)), 6)
        c.polygon(sh.tube(ends, np.full(len(ends), 34 * S)), fill=collar, color="ink", width=1.0)
        crown = [p for p in a if p[1] > 1668 or (p[0] > 0 and p[1] > 1545)]
        c.polygon(q(*crown, (44, 1550), (36, 1590), (18, 1622), (-34, 1632), (-60, 1654), (-86, 1668)), fill=GREY, color="ink", width=0.9)
        c.polygon(sh.spline(q((6, 1600), (20, 1604), (26, 1590), (14, 1558), (5, 1566)), 5, closed=True), fill=SKIN, color="ink", width=0.8)
        return q

    # wall, window, floor
    c.polygon([(0.02, floor * S), (W - 0.02, floor * S), (W - 0.02, 0.02), (0.02, 0.02)], fill=WOOD, color="ink", width=0.8)
    c.rounded_rect(*P((1010, 1160))[0], *P((1420, 1800))[0], 0.02, fill=DARK, color="ink", width=1.4)
    c.circle(tuple(P((1310, 1690))[0]), 48 * S, fill="white", color="ink", width=0.6)
    c.segment(*P((1215, 1160), (1215, 1800)), color="ink", width=2.4)
    c.segment(*P((1010, 1480), (1420, 1480)), color="ink", width=2.4)
    # chair and stool
    for pts, v in ((((250, 1230), (292, 560), (250, floor)), 34), (((292, 520), (700, 520)), 40), (((668, 520), (700, floor)), 34), (((280, 250), (690, 250)), 22)):
        c.polygon(limb(pts, v), fill=WOOD, color="ink", width=1.0)
    c.polygon(P((900, 262), (1180, 262), (1180, 298), (900, 298)), fill=WOOD, color="ink", width=1.0)
    for a, b in ((930, 905), (1150, 1178)):
        c.polygon(limb(((a, 262), (b, floor)), 26), fill=WOOD, color="ink", width=1.0)
    # table
    top = 770
    c.polygon(P((1300, floor), (1340, floor), (1346, top - 40), (1290, top - 40)), fill=WOOD, color="ink", width=1.0)
    c.polygon(P((2170, floor), (2210, floor), (2220, top - 40), (2164, top - 40)), fill=WOOD, color="ink", width=1.0)
    # the person who reads: legs behind the table
    for x in (2440, 2540):
        c.polygon(limb(((x, 900), (x + 30, 480), (x + 20, floor + 50)), (170, 130, 96)), fill=COAT, color="ink", width=1.0)
        c.polygon(shape((x - 90, floor + 4), (x + 70, floor + 4), (x + 66, floor + 80), (x - 10, floor + 70), (x - 84, floor + 40)), fill=GREY, color="ink", width=1.0)
    c.polygon(shape((2590, 860), (2640, 1000), (2560, 1210), (2420, 1340), (2310, 1350), (2250, 1290), (2280, 1200), (2330, 1080), (2360, 940), (2390, 850)), fill=SHADE, color="ink", width=1.2)
    q = face(2290, 1330, 44, False, SHADE)
    c.path(sh.spline(q((-104, 1596), (-94, 1592), (-82, 1597)), 5), color="ink", width=1.1)
    c.path(sh.spline(q((-104, 1614), (-92, 1619), (-78, 1614)), 5), color="ink", width=1.2)
    c.path(q((-113, 1543), (-97, 1541)), color="ink", width=0.9)
    # table top and the things on it
    lamp = 1620
    for r, t in ((200, 0.93), (135, 0.86)):
        c.circle(tuple(P((lamp, top + 262))[0]), r * S, fill=tint("rna", t), color=None)
    c.polygon(P((1260, top - 40), (2250, top - 40), (2250, top), (1260, top)), fill=WOOD, color="ink", width=1.1)
    coil = 1392
    c.polygon(P((coil - 95, top), (coil + 95, top), (coil + 95, top + 26), (coil - 95, top + 26)), fill=GREY, color="ink", width=0.8)
    c.polygon(P((coil - 70, top + 26), (coil + 70, top + 26), (coil + 70, top + 130), (coil - 70, top + 130)), fill=PALE, color="ink", width=0.9)
    for k in range(9):
        c.segment(*P((coil - 58 + 14.5 * k, top + 26), (coil - 58 + 14.5 * k, top + 130)), color="accent", width=1.0)
    c.polygon(shape((lamp - 52, top), (lamp + 52, top), (lamp + 20, top + 40), (lamp + 48, top + 90), (lamp + 26, top + 150), (lamp - 26, top + 150), (lamp - 48, top + 90), (lamp - 20, top + 40)), fill=GREY, color="ink", width=1.0)
    c.polygon(shape((lamp - 22, top + 150), (lamp + 22, top + 150), (lamp + 40, top + 235), (lamp + 20, top + 310), (lamp + 18, top + 390), (lamp - 18, top + 390), (lamp - 20, top + 310), (lamp - 40, top + 235)), fill=GLOW, color="ink", width=0.9)
    c.polygon(shape((lamp - 12, top + 180), (lamp + 12, top + 180), (lamp + 12, top + 215), (lamp, top + 262), (lamp - 12, top + 215)), fill="accent", color="ink", width=0.5)
    # the instrument: a base, a stand, a round scale, a needle
    ix, iy, r = 1880, top + 330, 158
    c.polygon(P((ix - 110, top), (ix + 110, top), (ix + 90, top + 34), (ix - 90, top + 34)), fill=GREY, color="ink", width=1.0)
    c.polygon(P((ix - 18, top + 34), (ix + 18, top + 34), (ix + 18, iy - r), (ix - 18, iy - r)), fill=GREY, color="ink", width=1.0)
    c.circle(tuple(P((ix, iy))[0]), r * S, fill="white", color="ink", width=1.8)
    for k in range(13):
        a = np.radians(30 + 10 * k)
        u = np.array([np.cos(a), np.sin(a)])
        c.segment(*P(np.array([ix, iy]) + u * r * (0.70 if k % 3 == 0 else 0.80), np.array([ix, iy]) + u * r * 0.90), color="ink", width=0.9)
    a = np.radians(58)
    u = np.array([np.cos(a), np.sin(a)])
    c.segment(*P(np.array([ix, iy]) - 0.45 * r * u, np.array([ix, iy]) + 0.86 * r * u), color="accent", width=2.2)
    c.circle(tuple(P((ix, iy))[0]), 12 * S, fill="ink", color="ink")
    # paper, pencil, arm of the person who reads
    c.polygon(P((2058, top + 2), (2228, top + 2), (2262, top + 20), (2092, top + 20)), fill="white", color="ink", width=0.9)
    c.segment(*P((2128, top + 22), (2196, top + 122)), color="ink", width=2.2)
    c.polygon(limb(((2370, 1270), (2392, 1080), (2360, 960), (2230, 868)), (120, 112, 96, 74)), fill=SHADE, color="ink", width=1.1)
    c.polygon(shape((2236, 910), (2190, 890), (2148, 846), (2150, 822), (2190, 818), (2246, 838)), fill=SKIN, color="ink", width=1.0)
    # the person in the chair
    c.polygon(limb(((430, 620), (640, 636), (820, 610), (850, 400), (842, floor + 70)), (190, 180, 140, 120, 88)), fill=COAT, color="ink", width=1.1)
    c.polygon(shape((790, floor + 4), (960, floor + 4), (985, floor + 30), (900, floor + 62), (880, floor + 96), (796, floor + 92)), fill=GREY, color="ink", width=1.0)
    c.polygon(limb(((900, 430), (930, 380), (945, 340)), (92, 78, 70)), fill=SKIN, color="ink", width=1.0)
    c.polygon(shape((905, 302), (1100, 300), (1126, 312), (1118, 334), (1040, 352), (975, 392), (908, 372)), fill=SKIN, color="ink", width=1.1)
    c.path(sh.spline(P((1090, 302), (1084, 318), (1092, 334)), 4), color="ink", width=0.7)
    c.polygon(limb(((420, 640), (660, 676), (850, 660), (905, 540), (915, 430)), (200, 190, 150, 122, 118)), fill=COAT, color="ink", width=1.1)
    c.polygon(shape((330, 560), (560, 570), (600, 690), (560, 900), (548, 1090), (490, 1190), (420, 1200), (340, 1130), (310, 900)), fill=CLOTH, color="ink", width=1.2)
    q = face(440, 1190, 0, True, CLOTH)
    c.path(sh.spline(q((-102, 1594), (-92, 1589), (-80, 1594)), 5), color="ink", width=1.3)
    c.path(sh.spline(q((-104, 1614), (-92, 1618), (-78, 1614)), 5), color="ink", width=1.2)
    c.path(q((-113, 1543), (-97, 1541)), color="ink", width=0.9)
    c.polygon(limb(((430, 1110), (446, 900), (520, 800), (700, 810)), (118, 112, 100, 74)), fill=CLOTH, color="ink", width=1.1)
    # the small lever and its wire
    c.segment(*P((800, 700), (762, 950)), color="ink", width=3.0)
    c.circle(tuple(P((762, 956))[0]), 15 * S, fill="ink", color="ink")
    fist(c, *P((715, 815))[0], 200 * S)
    c.spline(list(P((800, 700), (900, 610), (1120, 640), (1250, 760), (1300, top + 14))), color="ink", width=0.9)
    # two thin wires from the toe to the coil
    for dx, v in ((0, 318), (12, 330)):
        c.spline(list(P((1112 - dx, v), (1190, 420 + 4 * dx), (1240, 640 + 3 * dx), (1290, top + 60 + 3 * dx), (coil - 70, top + 60 + 3 * dx))), color="accent", width=1.1)
