"""P1, Chapter 6, fig:p1-06-green-stems (section 1). Three stems cut across, and one strand enlarged."""

import math

import numpy as np

from _p1_06 import SOFT, lead, oval, say, strand, w
from bhb.figlib import figure, tint

W, H = w(1), 2.95
Y = 2.14
R = 0.74
SKIN = tint("plastid", 0.55)


def ring(c, x, r, n, s, a0=90.0):
    for k in range(n):
        a = a0 + 360 * k / n
        strand(c, x + r * math.cos(math.radians(a)), Y + r * math.sin(math.radians(a)), s, a)


@figure("p1-06-green-stems", size=(W, H), aspect="equal",
        alt="Three stems cut across. Panel a, water spinach: a round stem with a large empty middle and one ring of 14 small strands in the wall. Panel b, common bean: seven rounded ridges, a filled middle, and one ring of 21 "
            "strands, a large one at each ridge and two small ones between. Panel c, rice: a round stem with an empty middle, 22 small strands near the skin and 18 larger strands further in. Below, one strand enlarged: xylem towards the "
            "middle, phloem towards the skin.")
def stems(c):
    c.view(0, W, 0, H)
    xs = (0.86, W / 2, W - 0.86)
    # (a) water spinach
    x = xs[0]
    c.polygon(oval(x, Y, R), fill=SOFT, color=SKIN, width=2.0)
    c.polygon(oval(x, Y, 0.45), fill="white", color="ink", width=0.8)
    ring(c, x, 0.595, 14, 0.17)
    say(c, x, Y, "empty")
    # (b) bean
    x = xs[1]
    t = np.linspace(0, 2 * math.pi, 240, endpoint=False)
    r = R * (0.95 + 0.055 * np.cos(7 * (t - math.pi / 2)))
    c.polygon(np.stack([x + r * np.cos(t), Y + r * np.sin(t)], axis=1), fill=SOFT, color=SKIN, width=2.0)
    for k in range(21):
        a = 90 + 360 * k / 21
        big = k % 3 == 0
        q = 0.555 if big else 0.535
        strand(c, x + q * math.cos(math.radians(a)), Y + q * math.sin(math.radians(a)), 0.215 if big else 0.125, a)
    say(c, x, Y, "filled")
    # (c) rice
    x = xs[2]
    c.polygon(oval(x, Y, R), fill=SOFT, color=SKIN, width=2.0)
    c.polygon(oval(x, Y, 0.30), fill="white", color="ink", width=0.8)
    ring(c, x, 0.655, 22, 0.105)
    ring(c, x, 0.465, 18, 0.155, 90 + 10)
    say(c, x, Y, "empty")
    for x, k, name in zip(xs, "abc", ("water spinach", "common bean", "rice"), strict=True):
        say(c, x, 1.26, f"({k})~{name}")
    # one strand
    y = 0.60
    strand(c, W / 2, y, 1.10, 0)
    say(c, W / 2 - 1.15, y + 0.11, "xylem", pos="left")
    say(c, W / 2 + 1.15, y + 0.11, "phloem", pos="right")
    lead(c, (W / 2 - 1.12, y + 0.11), (W / 2 - 0.40, y + 0.11))
    lead(c, (W / 2 + 1.12, y + 0.11), (W / 2 + 0.44, y + 0.11))
    c.arrow((W / 2 - 0.62, y - 0.18), (W / 2 - 1.10, y - 0.18), width=0.9)
    c.arrow((W / 2 + 0.62, y - 0.18), (W / 2 + 1.10, y - 0.18), width=0.9)
    say(c, W / 2 - 1.15, y - 0.18, "to the middle", pos="left")
    say(c, W / 2 + 1.15, y - 0.18, "to the skin", pos="right")
    say(c, W / 2, 0.10, "one strand, enlarged")
