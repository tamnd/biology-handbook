"""A2, Chapter 5, fig:a2-05-sliding-strip (section 4). One turn of one myosin head, in four panels. Not to scale."""

import numpy as np

from _a2_05 import SHADE, WORK, oval, say, tube, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
D = 0.30               # the distance of two beads
STEP = 0.30
PANELS = 4             # one panel for each step of mech:a2-05-sliding-strip
ALT = ("Four panels, one below the other. In each a thick filament lies below with one large head, and a thin filament made of beads lies above. Panel a: small dots "
       "of calcium sit on the thin filament, the head stands upright and is free. Panel b: the head touches a marked bead. Panel c: the head leans to the left and "
       "the marked bead has moved to the left with it. Panel d: the head is free again and upright, and the marked bead stays at its new place. A dashed line "
       "through all panels shows where the marked bead was at the start.")


@figure("a2-05-sliding-strip", size=(W, H), aspect="equal", alt=ALT)
def strip(c):
    c.view(0, W, 0, H)
    x0, x1, mark = 0.10, 3.45, 1.95
    row = 0.86
    c.path([(mark, 0.06), (mark, H - 0.04)], color="ink", width=0.8, dash="dashed")
    words = ("(a)~calcium opens the way", "(b)~the head binds", "(c)~the head pulls", "(d)~ATP: the head lets go")
    for k in range(PANELS):
        y = H - 0.60 - row * k
        shift = -STEP if k > 1 else 0.0
        up = y + 0.20
        for i in range(-9, 8):
            x = mark + shift + i * D
            if x0 + 0.1 < x < x1 - 0.05:
                for dx, dy in ((0.0, 0.05), (0.15, 0.01)):
                    if x + dx < x1 - 0.05:
                        c.circle((x + dx, up + dy), 0.085, fill=tint("ink", 0.25) if i == 0 and dx == 0 else "white", color="ink", width=0.8)
        for i in (-4, 0, 4):
            x = mark + shift + i * D + 0.15
            if x0 < x < x1 and k < 3:
                c.circle((x, up + 0.13), 0.04, fill="accent", color="white", width=0.4)
        c.rounded_rect(x0, y - 0.32, x1, y - 0.17, 0.05, fill=SHADE, color="ink", width=0.9)
        foot = np.array([mark + 0.08, y - 0.19])
        tip = np.array([(mark + 0.05, y + 0.09), (mark, y + 0.17), (mark - STEP, y + 0.17), (mark + 0.05, y + 0.09)][k])
        knee = foot + [(0.0, 0.09), (0.0, 0.11), (-0.09, 0.09), (0.0, 0.09)][k]
        c.path([foot, knee], color="ink", width=3.4)
        v = tip - knee
        c.polygon(tube([knee, knee + 0.55 * v, tip], np.array([0.09, 0.19, 0.17, 0.08])), fill=WORK, color="ink", width=0.9)
        if k == 2:
            c.arrow((mark - 0.10, up + 0.25), (mark - 0.62, up + 0.25), color="accent", width=1.8)
        say(c, x1 + 0.12, y + 0.02, words[k], pos="right")
