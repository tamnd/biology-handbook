"""A2, Chapter 10, fig:a2-10-one-beat (section 3). The left half of the heart in one beat, with the pressure below. The curves are drawn by hand through usual values."""

from _a2_10 import PALE, left_half, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph
from bhb.figlib.bio import shape as sh

PANELS = 4           # one drawing for each step of mech:a2-10-one-beat
W, H = w(1), 3.60
X = (0.92, 2.14, 3.36, 4.58)

VENTRICLE = [(0.0, 100), (0.02, 74), (0.045, 32), (0.07, 9), (0.10, 2), (0.16, 3), (0.30, 5), (0.43, 6), (0.48, 9), (0.53, 8), (0.55, 30), (0.58, 80), (0.61, 107), (0.65, 118), (0.68, 120), (0.72, 117), (0.76, 109), (0.80, 100)]
AORTA = [(0.0, 100), (0.03, 99), (0.10, 97), (0.20, 92.5), (0.30, 88), (0.45, 83), (0.54, 80.6), (0.57, 80), (0.585, 83), (0.60, 94), (0.62, 107), (0.65, 116.5), (0.68, 118.5), (0.72, 116), (0.76, 109), (0.80, 100)]


@figure("a2-10-one-beat", size=(W, H), aspect="equal",
        alt="Four small drawings of the left half of the heart in a row, and a graph of pressure below them. 1, the rooms fill: the valve between atrium and ventricle is open "
            "and the exit is shut. 2, the atria push: the atrium is small, the same valve is open. 3, all doors shut: both valves are closed and arrows press from the wall "
            "of the ventricle. 4, the blood leaves: the exit is open and the ventricle is smaller. In the graph the time runs from 0 to 0.8 seconds and the pressure from 0 "
            "to 120 millimetres of mercury. The curve of the ventricle is near zero until 0.53 seconds, climbs to 120 at about 0.68 seconds and falls. The curve of the "
            "aorta falls slowly from 100 to 80 until 0.58 seconds, then follows the ventricle to 120.")
def one_beat(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 0.8), (0, 130), box=(0.62, 0.40, 4.40, 1.44))
    for a, b, k in ((0.0, 0.43, 1), (0.43, 0.53, 2), (0.53, 0.58, 3), (0.58, 0.80, 4)):
        p, q = f(a, 0), f(b, 130)
        if k % 2 == 0:
            c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=PALE, color=None)
        c.text(((p[0] + q[0]) / 2, q[1] + 0.09), r"\textbf{" + str(k) + "}")
    f.axes("", "", xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[0, 40, 80, 120], grid=False, over=0.08)
    for pts, colour, wide in ((AORTA, "series1", 1.6), (VENTRICLE, "series5", 2.2)):
        c.path([f(*q) for q in sh.spline(pts, 8)], color=colour, width=wide)
    say(c, 0.10, 1.66, "mmHg", pos="right")
    say(c, 2.51, 0.07, "time in seconds")
    say(c, f(0.13, 0)[0], f(0, 107)[1], "aorta", color="series1", pos="right")
    say(c, f(0.12, 0)[0], f(0, 22)[1], "ventricle", color="series5", pos="right")
    # the four drawings
    y = 1.98
    a = left_half(c, X[0], y, full=0.94)
    a.arrow((0.24, 1.30), (0.20, 0.96), (0.14, 0.52))
    b = left_half(c, X[1], y, full=1.0, atrium=0.0)
    b.arrow((0.21, 1.22), (0.20, 0.70))
    for p, q in (((-0.04, 1.30), (0.11, 1.22)), ((0.52, 1.30), (0.36, 1.22))):
        b.arrow(p, q, color="ink", width=1.4)
    d = left_half(c, X[2], y, full=1.0, inlet=False)
    for p, q in (((-0.37, 0.62), (-0.14, 0.62)), ((0.37, 0.62), (0.14, 0.62)), ((0.0, 0.08), (0.0, 0.34))):
        d.arrow(p, q, color="ink", width=1.4)
    e = left_half(c, X[3], y, full=0.66, inlet=False, outlet=True)
    e.arrow((0.02, 0.44), (-0.14, 0.80), (-0.21, 1.08), (-0.25, 1.46))
    for x, words in zip(X, ("1  the rooms fill", "2  the atria push", "3  all doors shut", "4  the blood leaves"), strict=True):
        say(c, x, 1.84, words)
