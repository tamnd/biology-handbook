"""E4, Chapter 9, fig:e4-09-prototaxites. A column of Prototaxites beside a person and plants of its time.

Heights after Honegger and others (2018): longest log 8.8 m, 1.2 m across, Saudi Arabia; and Loron and others (2026):
three kinds of tubes, about 10 micrometres wide, 20 to 40, and about 40 with bands. The column is restored from logs that
lie in rock; its top and its foot are not known. The tubes are schematic, drawn to one scale."""
import math
import random

from _e4_09 import GREEN, Stems, bar, smooth, w

from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

W, H = w(1), 3.5
M = 0.345


@figure("e4-09-prototaxites", size=(W, H), aspect="equal",
        alt="A dashed column 8 metres high stands on the ground without branches. Beside it lies a log drawn with full lines, a "
            "person of 1.7 metres stands to the right, and at their feet grow plants no higher than 40 centimetres. A scale on "
            "the left runs from 0 to 8 metres. On the right a round lens shows the inside: many thin tubes, some wider ones and one "
            "wide tube with bands across it, beside a bar of 50 micrometres.")
def proto(c):
    c.view(0, W, 0, H)
    g = 0.34
    c.polygon([(0.36, 0.06), (0.36, g), (3.36, g), (3.36, 0.06)], fill=tint("membrane", 0.78), color=None, width=0)
    c.segment((0.36, g), (3.36, g), color="membrane", width=0.8)
    for k in range(0, 9, 2):
        c.segment((0.36, g + k * M), (0.42, g + k * M), color="ink", width=0.6)
        c.text((0.34, g + k * M), str(k), pos="left")
    c.segment((0.42, g), (0.42, g + 8 * M), color="ink", width=0.6)
    c.text((0.42, g + 8 * M + 0.04), "metres", pos="above")
    x = 1.18
    left = smooth([(x - 0.23, g), (x - 0.19, g + 0.3), (x - 0.175, g + 1.2), (x - 0.16, g + 2.2), (x - 0.12, g + 2.62), (x - 0.02, g + 8 * M)])
    right = smooth([(x + 0.02, g + 8 * M), (x + 0.12, g + 2.6), (x + 0.15, g + 2.1), (x + 0.18, g + 1.1), (x + 0.20, g + 0.3), (x + 0.24, g)])
    c.polygon(left + right, fill=tint("rna", 0.88), color="rna", width=0.9, dash="dashed")
    c.text((x + 0.30, g + 2.05), "restored", pos="right")
    lx = 1.62
    c.polygon([(lx, g + 0.03), (lx + 0.78, g + 0.02), (lx + 0.80, g + 0.32), (lx + 0.02, g + 0.36)], fill=tint("rna", 0.50), color="rna", width=1.0)
    c.spline([(lx + 0.80, g + 0.02), (lx + 0.85, g + 0.17), (lx + 0.80, g + 0.32), (lx + 0.75, g + 0.17)], color="rna", width=1.0,
             closed=True, fill=tint("rna", 0.72))
    for k in (0.10, 0.17, 0.24):
        c.path([(lx + 0.03, g + k + 0.02), (lx + 0.4, g + k), (lx + 0.74, g + k)], color="rna", width=0.5)
    c.text((lx + 0.42, g + 0.42), "found as logs", pos="above")
    ph.person(c, (2.92, g), 1.7 * M)
    rng = random.Random(3)
    for k in range(15):
        px = (0.52 + 0.09 * k) if k < 4 else (2.54 + 0.05 * (k - 4) + (0.30 if k > 7 else 0))
        c.segment((px, g), (px + rng.uniform(-0.02, 0.02), g + rng.uniform(0.15, 0.40) * M), color=GREEN, width=1.0)
    X, Y, R = 4.38, 1.92, 0.88
    um = 0.0068
    c.circle((X, Y), R, color="ink", width=1.0, fill=tint("rna", 0.92))

    def tube(off, wid, seed, bands=False, k=0.6):
        r2 = random.Random(seed)
        L = math.sqrt(max(0.0, (R - 0.03) ** 2 - (abs(off) + wid * um / 2 + 0.03) ** 2))
        pts = [(X + off + r2.uniform(-0.012, 0.012), Y - L + 2 * L * i / 6) for i in range(7)]
        st = Stems(c, color="rna", k=k, width=0.5)
        ln = st.add(pts, wid * um, wid * um)
        st.draw()
        if bands:
            for q in range(3, len(ln) - 2, 3):
                c.segment((ln[q][0] - wid * um / 2, ln[q][1] - 0.012), (ln[q][0] + wid * um / 2, ln[q][1] + 0.012), color="rna", width=1.5)

    o = -0.79
    seq = [10, 10, 10, 10, 28, 10, 10, 10, 10, 10, 40, 10, 10, 10]
    for i, s in enumerate(seq):
        tube(o + s * um / 2, s, i, bands=s == 40, k=0.35 if s == 40 else 0.72)
        o += s * um + 0.016
    bar(c, X - 25 * um, 0.80, 50 * um, "50 µm")
    c.text((X, 2.92), "tubes inside", pos="above")
