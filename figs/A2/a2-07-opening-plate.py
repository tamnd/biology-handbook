"""A2, Chapter 7, fig:a2-07-opening-plate (index.md). A person drinks tea at a table. The outline of the head and the trunk is the true side view of the shared outlines of the volume (BodyParts3D). The arm, the hair, the clothes and all things in the room are added by hand, with the lengths of an adult."""

import numpy as np

from _a2_07 import BONE, FAINT, GREY, MID, NERVE, PALE, SHADE, SKIN, lead, oval, say, w
from _a2_body import Body, outlines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.40
WOOD = tint("rna", 0.62)
GLOW = tint("rna", 0.80)


@figure("a2-07-opening-plate", size=(W, H), aspect="equal",
        alt="A person sits at a table in the morning and holds a cup of tea near the mouth. A kettle steams on the table, and the sun stands low in the window. Six "
            "short lines lead from the person to six labels: light at the eye, sound at the ear, smell at the nose, taste at the mouth, touch and warmth at the hand, and stretch "
            "at the arm.")
def opening_plate(c):
    c.view(0, W, 0, H)
    b = Body(c, view="side", at=(3.46, 0.04), s=1 / 292, about=(0, 780))
    p = b.p
    P = lambda *pts: [p(*q) for q in pts]
    closed = lambda *pts, k=8: sh.spline(np.array(P(*pts)), k, closed=True)
    # the window with a low sun
    c.rounded_rect(0.10, 1.96, 1.16, 3.30, 0.03, fill=GLOW, color="ink", width=1.4)
    c.polygon(oval(0.70, 2.30, 0.17), fill=tint("rna", 0.35), color="none", width=0)
    hill = sh.spline(np.array([(0.10, 2.18), (0.40, 2.30), (0.75, 2.20), (1.16, 2.32)]), 10)
    c.polygon([*hill, (1.16, 1.96), (0.10, 1.96)], fill=MID, color="ink", width=0.7)
    c.segment((0.63, 1.96), (0.63, 3.30), color="ink", width=1.4)
    c.segment((0.10, 2.70), (1.16, 2.70), color="ink", width=1.4)
    # chair
    c.path(P((150, 1210), (112, 850), (112, 780)), color="ink", width=3.4)
    c.path(P((112, 822), (-210, 822)), color="ink", width=3.4)
    c.path(P((-190, 822), (-200, 780)), color="ink", width=3.0)
    # leg under the table
    c.polygon(closed((70, 1000), (90, 900), (50, 838), (-150, 836), (-400, 838), (-470, 850), (-486, 910), (-450, 960), (-300, 975), (-120, 1000)), fill=GREY, color="ink", width=1.0)
    # head and trunk
    skin = outlines("surface/skin", "side")[0][0]
    skin = np.roll(skin, -int(np.argmin(skin[:, 1])), axis=0)
    top = [q for q in skin if q[1] > 1405]
    c.polygon(sh.spline(np.array(P(*top)), 4), fill=SKIN, color="ink", width=1.3)
    front = [q for q in skin if 900 < q[1] < 1428 and q[0] < 0]
    rear = [q for q in skin if 900 < q[1] < 1445 and q[0] > 0]
    c.polygon([*P(*front), *sh.spline(np.array(P(front[-1], (-50, 1430), (0, 1438), (62, 1462), rear[0])), 6), *P(*rear)] if front[0][1] < front[-1][1] else [*P(*rear), *P(*front)], fill=SHADE, color="ink", width=1.3)
    # hair, ear, eye, mouth
    crown = [q for q in skin if q[1] > 1672 or (q[0] > 0 and q[1] > 1535)]
    hair = [*crown, (44, 1545), (40, 1580), (26, 1612), (-8, 1622), (-34, 1628), (-52, 1650), (-78, 1668)]
    c.polygon(P(*hair), fill=GREY, color="ink", width=1.0)
    c.polygon(closed((6, 1600), (18, 1606), (28, 1594), (24, 1574), (14, 1556), (5, 1560), (6, 1580)), fill=SKIN, color="ink", width=1.0)
    c.path(sh.spline(np.array(P((11, 1596), (20, 1592), (17, 1578))), 6), color="ink", width=0.7)
    c.path(sh.spline(np.array(P((-100, 1597), (-92, 1602), (-80, 1598))), 6), color="ink", width=1.1)
    c.circle(p(-91, 1595), 0.017, fill="ink", color="ink")
    c.path(sh.spline(np.array(P((-100, 1614), (-90, 1619), (-76, 1615))), 6), color="ink", width=1.4)
    c.path(P((-112, 1543), (-97, 1541)), color="ink", width=1.0)
    # table with the kettle
    y = p(0, 1105)[1]
    c.polygon([(0.06, y - 0.10), (2.92, y - 0.10), (2.92, y), (0.06, y)], fill=WOOD, color="ink", width=1.0)
    c.polygon([(0.24, 0.04), (0.36, 0.04), (0.36, y - 0.10), (0.24, y - 0.10)], fill=WOOD, color="ink", width=1.0)
    x = 0.62
    c.spline([(x + 0.24, y + 0.18), (x + 0.42, y + 0.26), (x + 0.50, y + 0.46), (x + 0.56, y + 0.47)], color="ink", width=6.0)
    c.spline([(x + 0.24, y + 0.18), (x + 0.42, y + 0.26), (x + 0.50, y + 0.46), (x + 0.545, y + 0.468)], color=PALE, width=4.0)
    c.polygon(sh.spline(np.array([(x - 0.30, y + 0.005), (x + 0.30, y + 0.005), (x + 0.33, y + 0.16), (x + 0.22, y + 0.40), (x, y + 0.47), (x - 0.22, y + 0.40), (x - 0.33, y + 0.16)]), 8, closed=True), fill=PALE, color="ink", width=1.1)
    c.spline([(x - 0.20, y + 0.42), (x - 0.22, y + 0.62), (x, y + 0.70), (x + 0.22, y + 0.62), (x + 0.20, y + 0.42)], color="ink", width=2.4)
    c.circle((x, y + 0.49), 0.035, fill="ink", color="ink")
    for k in range(3):
        t = np.linspace(0, 1, 30)
        c.path(np.stack([x + 0.60 + 0.09 * k + 0.08 * t + 0.03 * np.sin(8 * t + k), y + 0.54 + 0.40 * t], axis=1), color=GREY, width=1.2)
    # cup, arm and hand
    a = np.array(P((-212, 1550), (-139, 1550), (-146, 1486), (-158, 1474), (-194, 1474), (-206, 1486)))
    c.polygon(a, fill="white", color="ink", width=1.2)
    c.polygon(closed((-40, 1396), (4, 1412), (42, 1392), (52, 1340), (22, 1250), (-30, 1150), (-58, 1098), (-96, 1082), (-134, 1106), (-146, 1160), (-160, 1260), (-172, 1360), (-178, 1418), (-134, 1424), (-122, 1350), (-104, 1262), (-80, 1212), (-62, 1290), (-56, 1350), k=8), fill=SHADE, color="ink", width=1.3)
    c.polygon(closed((-180, 1412), (-134, 1420), (-130, 1452), (-134, 1482), (-150, 1500), (-196, 1504), (-208, 1498), (-206, 1488), (-196, 1470), (-186, 1448)), fill=SKIN, color="ink", width=1.1)
    for v in (1489, 1476):
        c.path(P((-204, v), (-168, v + 3)), color="ink", width=0.7)
    # labels
    say(c, 1.80, 3.26, "light", pos="left")
    lead(c, (1.84, 3.22), p(-101, 1598))
    say(c, 1.80, 2.94, "smell", pos="left")
    lead(c, (1.86, 2.92), p(-128, 1571))
    say(c, 1.80, 2.62, "taste", pos="left")
    lead(c, (1.84, 2.63), (2.60, 2.72), p(-113, 1548))
    say(c, 1.98, 2.20, "touch")
    say(c, 1.98, 2.03, "and warmth")
    lead(c, (2.22, 2.22), p(-206, 1484))
    say(c, 4.56, 3.10, "sound")
    lead(c, (4.28, 3.06), p(26, 1590))
    say(c, 4.62, 2.05, "stretch")
    lead(c, (4.32, 2.03), p(-8, 1300))
