"""E4, Chapter 9, fig:e4-09-cooksonia. A piece of Cooksonia and a cut through its stalk.

Redrawn in outline after the descriptions of Lang (1937) and Edwards and Kenrick (2015): forked stalks without leaves,
wide spore cases at the tips, pieces a few centimetres long at most. Full lines: a piece as it is found. Dashed: restored.
The cut stalk is schematic: skin, pore, soft tissue, strand of tubes with thickenings."""
import math
import random

from _e4_09 import GREEN, Stems, bar, cooksonia_tip, ell, stalk, w

from bhb.figlib import figure, tint

W, H = w(1), 2.75
CM = 0.50


def arm(c, pts, w0, w1, dash="solid", fill=True):
    return stalk(c, pts, w0, w1, dash=dash, fill=fill, width=0.8, k=0.45)


@figure("e4-09-cooksonia", size=(W, H), aspect="equal",
        alt="On the left a slab of grey rock holds the found upper part of a small plant: two thin stalks, each forked, with a "
            "wide lens-shaped spore case at each of four tips. Below the slab dashed lines continue the stalks to a restored "
            "lower part. A bar shows one centimetre. On the right a round cut through a stalk shows a waxy skin with one pore, "
            "soft green tissue and a small strand of tubes in the middle.")
def cooksonia(c):
    c.view(0, W, 0, H)
    slab = [(0.10, 1.02), (0.60, 0.92), (1.30, 0.98), (2.10, 0.90), (2.36, 1.40), (2.30, 2.12), (2.40, 2.62), (1.40, 2.70),
            (0.55, 2.60), (0.08, 2.68), (0.14, 1.80)]
    c.polygon(slab, fill=tint("muted", 0.82), color="muted", width=0.7)
    s = 0.24
    arm(c, [(1.22, 0.28), (1.20, 0.60), (1.24, 0.94)], 0.060, 0.056, dash="dashed", fill=False)
    c.path([(0.86, 0.30), (1.04, 0.26), (1.22, 0.27), (1.44, 0.24), (1.62, 0.29)], color=GREEN, width=0.8, dash="dashed")
    st, ends = Stems(c, k=0.5, width=0.8), []
    st.add([(1.24, 0.96), (1.23, 1.08), (1.22, 1.20)], 0.056, 0.054)
    for pts, tips in ((((1.22, 1.18), (1.06, 1.42), (0.86, 1.60)), (((0.66, 1.80), (0.56, 2.06)), ((0.94, 1.84), (0.98, 2.14)))),
                      (((1.22, 1.18), (1.42, 1.48), (1.62, 1.70)), (((1.52, 1.94), (1.48, 2.20)), ((1.84, 1.88), (1.96, 2.06))))):
        st.add(list(pts), 0.052, 0.048)
        st.c_round(pts[0], 0.026)
        st.c_round(pts[-1], 0.024)
        for m, q in tips:
            st.add([pts[-1], m, q], 0.046, 0.042)
            ends.append((q, math.degrees(math.atan2(q[1] - m[1], q[0] - m[0]))))
    st.draw()
    for q, ang in ends:
        cooksonia_tip(c, q, 90 + 0.7 * (ang - 90), s)
    bar(c, 0.24, 0.62, CM, "1 cm")
    c.text((1.74, 0.62), "restored", pos="right")
    c.text((1.74, 1.10), "found", pos="center")
    x, y, r = 3.84, 1.44, 0.86
    c.circle((x, y), r, color=GREEN, width=2.6, fill=tint(GREEN, 0.62))
    rng = random.Random(5)
    for ring in (0.765, 0.66, 0.555, 0.45, 0.345):
        n = int(2 * math.pi * ring / 0.108)
        s0 = rng.uniform(0, 1)
        for i in range(n):
            t = 2 * math.pi * (i + s0) / n
            c.circle((x + ring * math.cos(t), y + ring * math.sin(t)), 0.047, color=GREEN, width=0.4, fill=tint(GREEN, 0.84), n=24)
    t0 = math.radians(38)
    for d in (-0.075, 0.075):
        ell(c, (x + r * math.cos(t0 + d), y + r * math.sin(t0 + d)), 0.075, 0.045, math.degrees(t0 + d) + 90,
            fill=tint(GREEN, 0.25), color=GREEN, width=0.8)
    c.circle((x + 0.765 * math.cos(t0), y + 0.765 * math.sin(t0)), 0.045, color=GREEN, width=0.4, fill="white", n=24)
    c.circle((x, y), 0.25, color="water", width=0.7, fill=tint("water", 0.85))
    for i in range(7):
        t = 2 * math.pi * i / 6
        p = (x, y) if i == 6 else (x + 0.155 * math.cos(t), y + 0.155 * math.sin(t))
        c.circle(p, 0.070, color="water", width=1.4, fill="white", n=30)
    c.segment((x + 0.93 * math.cos(t0), y + 0.93 * math.sin(t0)), (4.70, 2.30), color="ink", width=0.5)
    c.text((4.70, 2.32), "pore", pos="above")
    t1 = math.radians(140)
    c.segment((x + 0.88 * math.cos(t1), y + 0.88 * math.sin(t1)), (3.02, 2.30), color="ink", width=0.5)
    c.text((3.00, 2.32), "waxy skin", pos="above")
    c.segment((x, y - 0.12), (3.84, 0.42), color="ink", width=0.5)
    c.text((3.84, 0.40), "strand of tubes", pos="below")
