"""A2, Chapter 4, fig:a2-04-shoulder-hip (section 6). A shoulder and a hip in one scale. The outlines of the bones are those of the shared body of the volume; the sockets have the measured sizes of the text."""

import math

import numpy as np

from _a2_04 import w
from _a2_body import TONE, Body, outlines
from bhb.figlib import figure
from bhb.figlib.tikz import MAIN

W, H = w(1), 3.3
R = 24.0            # the radius of the ball in mm


def socket(b, m, lo, hi, thick):
    """A socket around the ball at m, cut through, from the angle lo to the angle hi in degrees."""
    t = np.radians(np.linspace(lo, hi, 40))
    r = R + 1.5
    a = [b.p(m[0] + r * math.cos(k), m[1] + r * math.sin(k)) for k in t]
    d = [b.p(m[0] + (r + thick) * math.cos(k), m[1] + (r + thick) * math.sin(k)) for k in t]
    b.c.polygon(np.array(a + d[::-1]), fill="accent", color="ink", width=0.7)


@figure("a2-04-shoulder-hip", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two drawings in the same scale, seen from the front. Left, the shoulder: the round head of the upper arm bone beside a small shallow socket on the edge of the "
            "shoulder blade, which covers a small part of the ball. Right, the hip: the round head of the thigh bone deep inside the cup of the pelvis, which covers about "
            "half of it. A bar marks 5 centimetres. In both drawings the socket is in colour.")
def two(a, d):
    s = 1 / 92
    for c in (a, d):
        c.view(0, 2.55, 0, 2.85)
    b = Body(a, at=(0.02, 0.02), s=s, about=(4, 1178))
    m = (165.0, 1390.0)
    b.draw("skeleton/scapula", side="left", fill=TONE["bone"], width=0.8)
    b.draw("skeleton/clavicle", side="left", fill=TONE["bone"], width=0.8)
    box = np.array([(0, 0.02), (2.7, 0.02), (2.7, 2.9), (0, 2.9)])
    a.shapes([np.array([b.p(*q) for q in outlines("skeleton/humerus", "front", "left")[0][0]])], fill=TONE["bone"], color="ink", width=0.8, clip=box, layer=MAIN)
    a.circle(b.p(*m), R * s, fill=TONE["bone"], color="ink", width=1.0)
    k = math.degrees(math.asin(19.5 / (R + 1.5)))
    socket(b, m, 180 - k, 180 + k, 5)
    b.bar(20, 1200, 50, r"5 cm")
    a.caption = "shoulder"

    b = Body(d, at=(0.35, 0.02), s=s, about=(4, 778))
    m = (88.0, 888.0)
    b.draw("skeleton/hip-bone", side="left", fill=TONE["bone"], width=0.8)
    d.shapes([np.array([b.p(*q) for q in outlines("skeleton/femur", "front", "left")[0][0]])], fill=TONE["bone"], color="ink", width=0.8, clip=box, layer=MAIN)
    d.circle(b.p(*m), R * s, fill=TONE["bone"], color="ink", width=1.0)
    socket(b, m, 62, 238, 5)
    d.caption = "hip"
