"""E1, Chapter 12, fig:e1-12-isthmus (03-a-sea-cut-in-two.md). Panel a: the isthmus of Panama from the public coast lines
of Natural Earth (1:50 million, refs/naturalearth2024.yaml), thinned, in kilometres east and north of 80.6 W, 8.8 N.
Panel b: the idea in three steps, with made-up dots."""

from _e1_12 import CODE, GREY, WARM, box, shrimp, w, words  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio.ink import scale_bar

LAND = [
    (-560, 255), (-353, 255), (-342, 237), (-313, 185), (-278, 138), (-267, 133), (-239, 97), (-221, 91), (-195, 70),
    (-191, 46), (-176, 46), (-181, 26), (-162, 15), (-130, 17), (-142, 38), (-122, 24), (-104, 3), (-66, -1),
    (-26, 10), (6, 31), (52, 46), (112, 89), (164, 82), (183, 70), (230, 67), (277, 49), (304, 30), (319, 10),
    (358, -18), (367, -34), (412, -79), (404, -92), (410, -98), (419, -97), (424, -89), (416, -37), (404, -25),
    (430, -12), (475, 21), (491, 52), (500, 60), (500, -250), (355, -250), (348, -235), (338, -234), (307, -185),
    (267, -140), (244, -100), (239, -82), (254, -79), (255, -61), (270, -46), (281, -57), (312, -74), (284, -53),
    (275, -34), (261, -45), (242, -33), (245, -44), (229, -19), (181, 15), (166, 22), (127, 23), (100, 6), (86, -18),
    (93, -23), (52, -50), (25, -57), (16, -65), (16, -80), (58, -126), (65, -145), (54, -152), (34, -153),
    (18, -170), (-7, -175), (-27, -176), (-33, -169), (-35, -152), (-48, -121), (-51, -100), (-61, -105),
    (-65, -126), (-73, -131), (-99, -120), (-124, -74), (-151, -65), (-171, -67), (-179, -63), (-180, -54),
    (-194, -58), (-240, -55), (-249, -62), (-251, -81), (-277, -50), (-282, -24), (-295, -15), (-307, -9),
    (-297, -33), (-296, -44), (-330, -36), (-345, -21), (-331, 0), (-334, 26), (-345, 39), (-398, 74), (-438, 86),
    (-446, 94), (-444, 110), (-452, 122), (-486, 146), (-513, 162), (-510, 146), (-501, 136), (-480, 126),
    (-471, 114), (-496, 87), (-518, 113), (-552, 123), (-559, 129), (-560, 200), (-557, 216),
]
COIBA = [(-110, -163), (-129, -159), (-138, -150), (-133, -134), (-127, -131), (-118, -142), (-122, -146)]
DOTS = [(0.3, 0.3), (0.75, 0.72), (0.62, 0.25), (1.05, 0.4), (0.28, 0.75), (1.95, 0.7), (1.74, 0.3), (2.3, 0.35), (2.45, 0.75),
        (1.98, 0.22)]


@figure("e1-12-isthmus", size=(w(1), 2.55), panels=2, aspect="equal", share=False, ratios=(1.5, 1),
        alt="Two panels. Panel a is a map of Central America from Costa Rica to Colombia. A narrow bent strip of land,"
            " Panama, lies between the Caribbean Sea in the north and the Pacific Ocean in the south. A small drawing of"
            " a shrimp with one large claw stands on each side. A scale bar shows 200 kilometres. Panel b shows three"
            " steps from top to bottom: one box of water with ten dots of one shade that mix; the same box with a wall"
            " of land in the middle and five dots on each side; and two boxes in which the dots on the left are filled"
            " and those on the right are hollow.")
def isthmus(a, b):
    a.view(-560, 500, -250, 255)
    a.polygon(LAND, fill=tint("ink", 0.8), color="ink", width=0.7)
    a.polygon(COIBA, fill=tint("ink", 0.8), color="ink", width=0.6)
    a.text((-62, -36), "Panama", pos="center")
    a.text((-450, 208), "Costa Rica", pos="center")
    a.text((396, -145), "Colombia", pos="center")
    a.text((60, 215), "Caribbean Sea", pos="center")
    a.text((-330, -115), "Pacific Ocean", pos="center")
    shrimp(a, 60, 140, 44)
    shrimp(a, 150, -120, 44, fill=GREY)
    scale_bar(a, (-530, -205), 200, text="200 kilometres")
    a.caption = "Panama today"
    b.view(0, 4.9, -0.1, 5.0)
    for y, step, name in ((3.75, 0, "one population"), (2.0, 1, "land rises"), (0.25, 2, "two populations")):
        c = b
        words(c, 1.4, y + 1.24, name)
        if step == 0:
            box(c, 0.05, y, 2.75, y + 1.0, fill="white")
        else:
            box(c, 0.05, y, 1.25, y + 1.0, fill="white")
            box(c, 1.55, y, 2.75, y + 1.0, fill="white")
            box(c, 1.25, y, 1.55, y + 1.0, fill=tint("ink", 0.6))
        for k, (u, v) in enumerate(DOTS):
            left = u < 1.3
            c.circle((u, y + v), 0.09, fill="accent" if step == 2 and left else
                     "white" if step == 2 else WARM, color="accent", width=1.0)
    b.caption = "the idea in three steps"
