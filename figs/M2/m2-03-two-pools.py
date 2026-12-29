"""M2, Chapter 3, fig:m2-03-two-pools. NADPH from end to end, and the two pools on an axis in factors of ten."""

import math

from _m2_03 import RED, Mol, inch, lines, log_place, nicotinamide, square
from bhb.figlib import BACK, figure, tint

Y = 1.75
SUGAR_FILL = tint("ink", 0.86)


def ribose(c, x, y, r=0.155):
    q = [(x + r * math.sin(math.radians(72 * k)), y + r * math.cos(math.radians(72 * k))) for k in range(5)]
    c.path(q, closed=True, color="ink", width=1.0, fill=SUGAR_FILL)
    return q


def phosphate(c, x, y, mark=False):
    c.circle((x, y), 0.115, fill=tint("energy", 0.35 if mark else 0.80), color="energy" if mark else "ink", width=1.6 if mark else 0.9)
    c.label((x, y), r"\mathrm{P}", pos="center")


@figure("m2-03-two-pools", size=(5.29, 2.75),
        alt="Above: NADPH from end to end: the ring with a red hydrogen, a sugar, two phosphates, a second sugar with one"
            " more phosphate, marked, and adenine. Below: the ratio of empty to full on a logarithmic axis. NAD stands at"
            " 725; a bar for NADP goes from 0.001 to 0.015.")
def draw(c):
    inch(c)
    c.text((0.0, 2.18), "(a)", pos="right", gap=0)
    # one line from the ring to the adenine
    c.path([(0.71, Y), (3.93, Y)], color="ink", width=1.1, layer=BACK)
    Mol(c, (0.62, Y), "N1:N 0,0; C2 N1 120; C3 C2 180; C4 C3 240; C5 C4 300; C6 C5 0; H1:H C4 210; H2:H C4 150",
        rings="C2=C3 C6=C5 C6-N1", b=0.21, hi="H1 C4-H1", width=1.0)
    ribose(c, 1.25, Y)
    phosphate(c, 1.92, Y)
    phosphate(c, 2.40, Y)
    q = ribose(c, 3.07, Y)
    c.path([(q[2][0], q[2][1]), (3.26, Y - 0.38)], color="ink", width=1.1, layer=BACK)
    phosphate(c, 3.28, Y - 0.43, mark=True)
    # adenine: a ring of five and a ring of six with one side in common
    a = 0.15
    six = [(4.24 + a * math.sin(math.radians(60 * k)), Y + a * math.cos(math.radians(60 * k))) for k in range(6)]
    left = 4.24 - a * math.sin(math.radians(60))
    five = [(left, Y + a / 2), (left, Y - a / 2), (left - 0.143, Y - 0.121), (left - 0.231, Y), (left - 0.143, Y + 0.121)]
    for ring in (six, five):
        c.path(ring, closed=True, color="ink", width=1.0, fill=tint("series4", 0.72))
    c.text((0.0, Y - 0.32), "hydride", pos="right", gap=0, color=RED)
    c.text((4.16, Y + 0.32), "adenine", pos="center")
    c.text((3.44, Y - 0.43), "the extra phosphate", pos="right", gap=1)
    # (b) the pools
    x0, x1, y = 0.25, 5.0, 0.32
    c.text((0.0, 0.98), "(b)", pos="right", gap=0)
    for k in range(-3, 4):
        x = log_place(10.0**k, x0, x1, 0.001, 1000)
        c.path([(x, y), (x, y - 0.05)], color="ink", width=0.8)
        c.text((x, y - 0.06), f"{10.0**k:,.{max(0, -k)}f}", pos="below", gap=1)
    c.path([(x0 - 0.08, y), (x1 + 0.08, y)], color="ink", width=1.0)
    mid = log_place(1, x0, x1, 0.001, 1000)
    c.path([(mid, y), (mid, y + 0.62)], color="muted", width=0.8, dash="dashed")
    c.text((mid - 0.08, y + 0.52), "mostly full", pos="left", gap=0)
    c.text((mid + 0.08, y + 0.52), "mostly empty", pos="right", gap=0)
    b = log_place(0.015, x0, x1, 0.001, 1000)
    c.rounded_rect(x0, y + 0.13, b, y + 0.27, 0.03, fill=tint("ink", 0.45), color="ink", width=0.8)
    square(c, (b + 0.14, y + 0.20), cut=True)
    square(c, (log_place(725, x0, x1, 0.001, 1000), y + 0.20), full=False, word="left")
    lines(c, ((x0 + x1) / 2, y - 0.26), "empty ones for each full one", pos="below", gap=0)
