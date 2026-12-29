"""P1, Chapter 11, fig:p1-11-bean-and-grain (section 1). A soaked bean opened like a book, and a grain of rice cut along its length."""

import numpy as np

from _p1_11 import COAT, STEM, STORE, YOUNG, bean_line, lead, put, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
VW, VH = 2.60, 2.36


@figure("p1-11-bean-and-grain", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Panel a: a soaked bean opened into its two halves. The upper half is a thick pale seed leaf. The lower half is the other seed leaf and carries the young plant: a short "
            "root that points to the edge and two tiny folded leaves. A thin seed coat hangs at the edge of the lower half. Panel b: a grain of rice cut along its length. Most of it is the pale store. "
            "At the lower end lies the small young plant with a shoot, a root and one seed leaf that lies against the store like a shield. The husk is round it all.")
def seeds(a, b):
    for c in (a, b):
        c.view(0, VW, 0, VH)
    # the bean: the upper half
    q = put(1.42, 1.70, 1.36, 180)
    a.polygon(q(bean_line()), fill=STORE, color="ink", width=1.0)
    # the seed coat, half pulled off, behind the lower half
    k = put(1.42, 0.76, 1.36)
    a.polygon(k(np.vstack([sh.spline([(-0.44, 0.20), (-0.54, 0.02), (-0.46, -0.24), (-0.20, -0.32), (0.0, -0.27), (0.20, -0.33), (0.44, -0.25), (0.555, 0.0)], 8), sh.spline([(0.60, -0.10), (0.48, -0.34), (0.20, -0.42), (0.0, -0.36), (-0.22, -0.42), (-0.52, -0.32), (-0.62, 0.04), (-0.50, 0.24)], 8)])), fill=COAT, color="ink", width=0.8)
    a.polygon(k(bean_line()), fill=STORE, color="ink", width=1.0)
    # the young plant on the lower half
    axis = sh.resample(sh.spline([(-0.05, 0.02), (0.10, 0.02), (0.24, -0.05), (0.33, -0.17)], 16), n=40)
    for m, g in ((1, 0.10), (-1, -0.06)):
        a.polygon(k(sh.place(sh.spline([(0.0, 0.0), (0.09, 0.065), (0.20, 0.05), (0.29, 0.0), (0.18, -0.045), (0.08, -0.05)], 6, closed=True), (-0.04, 0.02), 180 + m * 22)), fill=YOUNG, color="ink", width=0.8)
    a.polygon(k(sh.tube(axis, np.linspace(0.085, 0.065, 40))), fill=STEM, color="ink", width=0.9)
    say(a, 0.02, 2.20, "seed leaf", pos="right")
    lead(a, (0.52, 2.10), (1.02, 1.80))
    say(a, 0.02, 1.22, "young leaves", pos="right")
    lead(a, (0.62, 1.12), (1.10, 0.84))
    say(a, 2.58, 1.22, "young root", pos="left")
    lead(a, (2.12, 1.12), (1.80, 0.64))
    say(a, 0.02, 0.12, "seed coat", pos="right")
    lead(a, (0.52, 0.20), (0.76, 0.42))
    a.caption = "a bean, opened"
    # the grain of rice, upright, cut along its length
    q = put(1.30, 1.20, 2.0, 90)
    b.polygon(q(sh.spline([(-0.52, -0.02), (-0.40, 0.17), (0.0, 0.235), (0.36, 0.15), (0.54, -0.02), (0.36, -0.16), (0.0, -0.215), (-0.42, -0.15)], 8, closed=True)), fill=COAT, color="ink", width=1.0)
    b.polygon(q(sh.spline([(-0.47, -0.02), (-0.36, 0.13), (0.0, 0.19), (0.33, 0.115), (0.45, 0.0), (0.33, -0.12), (0.0, -0.17), (-0.38, -0.12)], 8, closed=True)), fill=STORE, color="ink", width=1.0)
    # the young plant at one side of the lower end
    b.polygon(q(sh.spline([(-0.45, 0.02), (-0.38, 0.11), (-0.26, 0.145), (-0.13, 0.155), (-0.17, 0.09), (-0.26, 0.04), (-0.36, -0.01), (-0.43, -0.03)], 8, closed=True)), fill=YOUNG, color="ink", width=0.9)
    b.polygon(q(sh.spline([(-0.345, 0.085), (-0.29, 0.095), (-0.19, 0.142), (-0.265, 0.135), (-0.33, 0.118)], 6, closed=True)), fill="white", color="ink", width=0.8)
    b.polygon(q(sh.spline([(-0.345, 0.09), (-0.345, 0.06), (-0.395, 0.03), (-0.435, 0.01), (-0.41, 0.055), (-0.375, 0.095)], 6, closed=True)), fill=STEM, color="ink", width=0.8)
    say(b, 2.58, 1.62, "store", pos="left")
    lead(b, (1.94, 1.58), (1.42, 1.45))
    say(b, 2.58, 0.94, "seed leaf", pos="left")
    lead(b, (2.02, 0.90), (1.16, 0.72))
    say(b, 2.58, 0.24, "root", pos="left")
    lead(b, (2.24, 0.24), (1.23, 0.42))
    say(b, 0.02, 0.98, "shoot", pos="right")
    lead(b, (0.36, 0.90), (1.06, 0.68))
    say(b, 0.02, 1.90, "husk", pos="right")
    lead(b, (0.38, 1.77), (0.94, 1.56))
    b.caption = "a grain of rice, cut"
