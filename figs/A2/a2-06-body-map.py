"""A2, Chapter 6, fig:a2-06-body-map (03-the-map-of-the-nervous-system.md). Part a: skin and brain are the shared outlines of the volume, the cord is its band in the canal of the vertebrae, and the nerves are drawn by hand along their course. Part b: a scheme of a slice across the cord."""

import numpy as np

from _a2_06 import NERVE, cord, head, lead, line, say, w
from _a2_body import TONE, Body
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
ARM = [(0, 1480), (40, 1452), (120, 1408), (160, 1370), (190, 1230), (214, 1110), (246, 1000), (268, 890), (288, 800), (300, 738)]
SCIATIC = [(0, 1122), (14, 1040), (34, 950), (74, 880), (88, 780), (88, 600), (84, 470), (74, 300), (66, 120), (70, 50), (62, 14)]
FEMORAL = [(0, 1122), (24, 1060), (66, 960), (92, 880), (100, 740), (104, 610)]


@figure("a2-06-body-map", size=(W, H), aspect="equal",
        alt="Panel a: the outline of a standing body from the front, height 1.72 metres, with the brain in the skull, the spinal cord in the backbone and the course of a few large "
            "nerves to the arms and legs. Bars beside the body give three lengths: spinal cord 0.44 metres, from the cord in the neck to the fingertip about 0.8 metres, from the end "
            "of the cord to the big toe about 1.25 metres. Panel b: a slice across the spinal cord with a butterfly of grey matter in a rim of white matter. On one side a root with "
            "a swelling enters at the back, and another root leaves at the front. The two join to one spinal nerve.")
def body_map(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right")
    b = Body(c, view="front", at=(1.62, 0.05), s=3.42 / 1719)
    b.draw("surface/skin", fill=TONE["skin"], width=0.9)
    for m in (-1, 1):
        for way, wide in ((ARM, 1.2), (SCIATIC, 1.5), (FEMORAL, 1.0)):
            line(c, *[b.p(m * u, v) for u, v in way], color="ink", width=wide)
        for u, v in ((60, 1200), (75, 1290)):
            line(c, b.p(0, v + 14), b.p(m * u * 0.6, v + 6), b.p(m * u * 1.25, v - 24), color="ink", width=0.7)
    b.draw("nerves/spinal-cord", fill="accent", color="accent", width=1.0)
    b.draw("nerves/brain", fill="accent", width=0.7)
    for u, v0, v1 in ((-372, 738, 1480), (372, 1118, 1555), (372, 14, 1104)):
        c.segment(b.p(u, v0), b.p(u, v1), color="ink", width=1.4)
        for v in (v0, v1):
            c.segment(b.p(u - 14, v), b.p(u + 14, v), color="ink", width=1.4)
    x = b.p(-392, 0)[0]
    y = b.p(0, 1110)[1]
    for k, t in enumerate(("neck to", "fingertip", "0.8 m")):
        say(c, x, y - 0.165 * (k - 1), t, pos="left")
    x = b.p(392, 0)[0]
    y = b.p(0, 1336)[1]
    for k, t in enumerate(("spinal cord", "0.44 m")):
        say(c, x, y - 0.165 * (k - 0.5), t, pos="right")
    y = b.p(0, 560)[1]
    for k, t in enumerate(("cord to big toe", "1.25 m along", "the nerve")):
        say(c, x, y - 0.165 * (k - 1), t, pos="right")
    say(c, b.p(130, 0)[0], b.p(0, 1660)[1], "brain", pos="right")
    lead(c, b.p(126, 1658), b.p(56, 1645))
    # part b
    say(c, 3.52, H - 0.12, "(b)", pos="right")
    ox, oy, r = 4.02, 1.86, 0.44
    end, enter, cell, leave = cord(c, ox, oy, r, left=False)
    q = lambda u, v: (ox + r * u, oy + r * v)            # noqa: E731
    say(c, ox, oy + 0.62, "back")
    say(c, ox, oy - 0.60, "front")
    say(c, ox + 0.80, oy + 0.92, "back root")
    lead(c, (ox + 0.72, oy + 0.82), q(1.02, 1.12))
    say(c, ox + 0.74, oy - 0.92, "front root")
    lead(c, (ox + 0.70, oy - 0.82), q(1.10, -0.76))
    for p, d in ((q(1.94, 0.62), q(1.42, 1.06)), (q(1.46, -0.78), q(2.0, -0.40))):
        c.arrow(p, d, color="accent", width=2.0)
    say(c, q(2.14, 0.98)[0], q(0, 0.98)[1], "in", color="accent")
    say(c, q(2.10, 0)[0], q(0, -0.86)[1], "out", color="accent")
    say(c, W - 0.02, q(0, -1.42)[1] - 0.52, "spinal nerve", pos="left")
    lead(c, (W - 0.24, q(0, -1.42)[1] - 0.42), q(2.40, -0.24))
    say(c, 3.56, 0.62, "grey matter", pos="right")
    lead(c, (3.86, 0.72), q(-0.46, -0.44))
    say(c, 3.56, 3.06, "white matter", pos="right")
    lead(c, (3.80, 2.97), q(-0.70, 0.36))


if __name__ == "__main__":
    for way in (ARM, SCIATIC):
        p = sh.spline(np.array(way, float), 8)
        print(round(np.hypot(*np.diff(p, axis=0).T).sum()))
