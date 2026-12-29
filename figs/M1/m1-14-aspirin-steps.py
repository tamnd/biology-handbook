"""M1, Chapter 14, fig:m1-14-aspirin-steps. Aspirin in the tunnel of cyclooxygenase in four steps, a sketch, and under
them the reaction with its structures."""

import math

import numpy as np
from _m1_14 import ENZ, INH, RED, SUB, Mol, inch, lines
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:m1-14-aspirin


def tunnel(c, x, y):
    """The enzyme with its tunnel from below, and the serine at the narrow place. The active site is the wide end."""
    left = [(-0.50, 0), (-0.17, 0), (-0.17, 0.36), (-0.10, 0.50), (-0.10, 0.60), (-0.23, 0.76), (-0.23, 1.02), (0.0, 1.13)]
    right = [(0.23, 1.02), (0.23, 0.76), (0.10, 0.60), (0.10, 0.50), (0.17, 0.36), (0.17, 0), (0.50, 0)]
    c.polygon([(x + u, y + v) for u, v in left + right + [(0.50, 1.32), (-0.50, 1.32)]], fill=tint(ENZ, 0.75), color=ENZ,
              width=0.9)
    p = (x + 0.20, y + 0.55)
    c.circle(p, 0.095, fill=tint("series2", 0.72), color=ENZ, width=0.8)
    c.label(p, r"\mathrm{S}", pos="center", size="small")
    return p


def ring(c, x, y, r=0.085, color=INH):
    t = np.arange(6) * math.pi / 3 + math.pi / 6
    c.polygon([(x + r * math.cos(a), y + r * math.sin(a)) for a in t], fill=tint(color, 0.6), color=color, width=0.9)


def tag(c, x, y):
    """The acetyl group as a filled ball."""
    c.circle((x, y), 0.055, fill=INH, color=INH, width=0.8)


def fatty(c, x, y0, y1):
    """The substrate as a long wavy line."""
    t = np.linspace(0, 1, 40)
    c.spline([(x + 0.030 * math.sin(2 * math.pi * 2.7 * (y1 - y0) * u), y0 + (y1 - y0) * u) for u in t], color=SUB, width=2.2)


@figure("m1-14-aspirin-steps", size=(5.29, 3.25),
        alt="Four sketches of a plum enzyme with a tunnel that opens below and ends in a wider room, the active site. A ball"
            " marked S at the narrow place is a serine. Step 1: a wavy blue line, the fatty acid, reaches through the narrow"
            " place into the room. Step 2: aspirin, an orange ring with a dark ball, stands beside the serine. Step 3: the"
            " dark ball is on the serine and the ring leaves downwards. Step 4: the wavy line stops below the ball. Under the"
            " sketches is the reaction: serine with its O-H and aspirin give a serine with an acetyl group and salicylic"
            " acid.")
def draw(c):
    inch(c)
    y = 1.62
    names = ("the substrate|passes", "aspirin|comes in", "the acetyl group|stays", "the substrate|stops")
    for k, name in enumerate(names):
        x = 0.56 + 1.39 * k
        s = tunnel(c, x, y)
        stuck = (s[0] - 0.155, s[1])
        if k == 0:
            fatty(c, x - 0.02, y - 0.12, y + 1.0)
        elif k == 1:
            ring(c, x - 0.05, y + 0.36)
            c.path([(x - 0.02, y + 0.44), (x + 0.0, y + 0.53)], color=INH, width=1.0)
            tag(c, x + 0.02, y + 0.55)
        elif k == 2:
            tag(c, *stuck)
            c.path([stuck, (s[0] - 0.095, s[1])], color=INH, width=1.6)
            ring(c, x - 0.02, y + 0.12)
            c.arrow((x - 0.02, y + 0.0), (x - 0.02, y - 0.20), color=INH, width=1.2)
        else:
            tag(c, *stuck)
            c.path([stuck, (s[0] - 0.095, s[1])], color=INH, width=1.6)
            fatty(c, x - 0.02, y - 0.12, y + 0.42)
        lines(c, (x, y - 0.24), rf"{k + 1}. " + name, pos="below", gap=0)
    reaction(c)


HEX = "C1 0,0; C2 C1 90; C3 C2 30; C4 C3 -30; C5 C4 -90; C6 C5 210; "
BONDS = "C6-C1 C1=C2 C3=C4 C5=C6"


def reaction(c):
    """Serine and aspirin give acetyl-serine and salicylic acid."""
    y = 0.05
    b = 0.215
    s = Mol(c, (0.52, y + 0.40), "C1 0,0; O:OH C1 0", b=b)
    chip(c, s["C1"])
    c.label((0.99, y + 0.38), "+", pos="center")
    Mol(c, (1.22, y + 0.12), HEX + "C7 C3 90; O1:O C7 150 =; O2:OH C7 30; O3:O C4 30; "
            "C8 C4 30 0 2.0; O4:O C8 90 =; C9:CH3 C8 0", rings=BONDS + " O3-C8", b=b, base=INH, hi="O3-C8")
    c.arrow((2.52, y + 0.35), (2.86, y + 0.35), color="ink", width=1.0)
    t = Mol(c, (3.10, y + 0.32), "C1 0,0; O:O C1 0; C2 O 0; O2:O C2 90 =; C3:CH3 C2 0", b=b, base=INH, hi="O C1-O", tone="ink")
    chip(c, t["C1"])
    c.label((4.05, y + 0.32), "+", pos="center")
    Mol(c, (4.30, y + 0.12), HEX + "C7 C3 90; O1:O C7 150 =; O2:OH C7 30; O3:OH C4 30", rings=BONDS, b=b, base="ink")


def chip(c, p):
    c.circle((p[0] - 0.10, p[1]), 0.105, fill=tint("series2", 0.72), color=ENZ, width=0.8)
    c.label((p[0] - 0.10, p[1]), r"\mathrm{S}", pos="center", size="small")
