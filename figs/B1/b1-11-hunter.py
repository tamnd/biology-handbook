"""B1, Chapter 11, fig:b1-11-hunter (06-spirals-gliders-and-hunters.md). The round of Bdellovibrio in six panels."""

import math

import numpy as np

from _b1_11 import GREY, comma, number, oval, say, w, wavy
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
PW, PH = W / 3, H / 2
PANELS = 6
NAMES = ["it meets the prey", "it holds on", "it is inside", "it grows long", "it cuts itself up", "the young leave"]
OUT = tint("membrane", 0.84)
HUNT = "accent"


def thread(x, y, n=60):
    t = np.linspace(math.radians(200), math.radians(-115), n)
    r = np.linspace(0.33, 0.30, n)
    return np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)


@figure("b1-11-hunter", size=(W, H), aspect="equal",
        alt="Six panels in two rows. In each, a large cell with two outlines, the prey. Panel 1: a small comma with a tail swims up to the rod. Panel 2: it sticks to the outer outline. Panel 3: it is inside, between the two outlines, and the prey has become round. "
            "Panel 4: it has grown into a long bent thread, and the inner outline has shrunk. Panel 5: the thread is divided into five pieces. Panel 6: five small commas with tails leave through a hole in the empty shell.")
def hunter(c):
    c.view(0, W, 0, H)
    for k in range(6):
        x0, y0 = PW * (k % 3), PH * (1 - k // 3)
        x, y = x0 + PW / 2, y0 + 0.76
        number(c, x0 + 0.13, y0 + PH - 0.15, k + 1)
        say(c, x, y0 + 0.12, NAMES[k])
        if k < 2:
            u = x + 0.24
            c.polygon(sh.capsule(1.02, 0.52, 60) + np.array([u, y]), fill=OUT, color="membrane", width=1.2)
            c.polygon(sh.capsule(0.90, 0.40, 60) + np.array([u, y]), fill=GREY, color="ink", width=1.0)
            if k == 0:
                comma(c, x - 0.52, y + 0.02, 0.19, 0.08, 0, tail=0.20, fill=HUNT)
            else:
                comma(c, u - 0.51 - 0.10, y, 0.19, 0.08, 0, tail=0.20, fill=HUNT)
            continue
        r = 0.44
        if k < 5:
            c.circle((x, y), r, fill=OUT, color="membrane", width=1.2)
        if k == 2:
            c.circle((x + 0.075, y), 0.33, fill=GREY, color="ink", width=1.0)
            comma(c, x - 0.345, y, 0.18, 0.08, 90, fill=HUNT)
        elif k in (3, 4):
            c.circle((x, y), 0.20 if k == 3 else 0.13, fill=GREY, color="ink", width=1.0)
            line = thread(x, y)
            if k == 3:
                c.polygon(sh.tube(line, 0.09), fill=HUNT, color="ink", width=0.6)
            else:
                n = len(line)
                for i in range(5):
                    seg = line[int(i * n / 5) + 1:int((i + 1) * n / 5) - 1]
                    c.polygon(sh.tube(seg, 0.09), fill=HUNT, color="ink", width=0.6)
        elif k == 5:
            u = x - 0.28
            t = np.linspace(math.radians(24), math.radians(336), 60)
            shell = np.stack([u + r * np.cos(t), y + r * np.sin(t)], axis=1)
            c.polygon(shell, fill="white", color=None)
            c.path(shell, color="membrane", width=1.4)
            for px, py, ang in ((-0.20, 0.10, -10), (-0.12, -0.16, 12), (0.30, 0.03, 4), (0.64, 0.26, 24), (0.64, -0.24, -22)):
                comma(c, x + px, y + py, 0.18, 0.08, ang, tail=0.17, fill=HUNT)
