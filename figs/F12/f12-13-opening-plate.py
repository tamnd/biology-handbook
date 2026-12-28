"""F12, Chapter 13, fig:f12-13-opening-plate (index.md). A bedroom of the house on a Tuesday morning."""

import numpy as np

from _f12_13 import DARK, FAINT, GREY, PALE, RED, SHADE, SOFT, closed, crumpled, cup, ear, face, hair, limb, line, oval, put, tissue_box, w
from bhb.figlib import figure

W, H = w(1), 3.40
FLOOR = 0.56


def room(c):
    c.polygon([(0.03, FLOOR), (W - 0.03, FLOOR), (W - 0.03, H - 0.03), (0.03, H - 0.03)], fill=FAINT, color=None)
    c.polygon([(0.03, 0.03), (W - 0.03, 0.03), (W - 0.03, FLOOR), (0.03, FLOOR)], fill=PALE, color=None)
    c.segment((0.03, FLOOR), (W - 0.03, FLOOR), color="ink", width=1.0)
    # the opening of the window, a hill and a tree outside
    c.polygon([(1.02, 1.62), (2.14, 1.62), (2.14, 3.02), (1.02, 3.02)], fill="white", color="ink", width=1.8)
    c.spline([(1.04, 1.86), (1.32, 1.98), (1.62, 1.88), (1.90, 2.02), (2.12, 1.94)], color="ink", width=0.8)
    c.segment((1.84, 1.98), (1.84, 2.22), color="ink", width=1.6)
    c.polygon(oval(1.84, 2.36, 0.15, 0.19), fill=PALE, color="ink", width=0.8)
    # the wing, pushed outwards
    c.polygon([(1.04, 1.64), (1.44, 1.76), (1.44, 2.90), (1.04, 3.00)], fill=SHADE, color="ink", width=1.4)
    c.segment((1.04, 2.32), (1.44, 2.33), color="ink", width=0.9)
    c.circle((1.40, 2.10), 0.022, fill="ink", color=None)
    c.segment((0.94, 1.60), (2.22, 1.60), color="ink", width=2.8)
    # the curtain blows into the room
    c.polygon(closed((2.06, 3.12), (2.34, 3.12), (2.42, 2.86), (2.62, 2.52), (2.92, 2.28), (3.02, 2.12), (2.84, 2.08), (2.70, 1.92), (2.52, 1.90), (2.40, 1.76), (2.26, 1.86), (2.20, 2.20), (2.10, 2.66), n=6), fill=RED,
              color="ink", width=1.0)
    line(c, (2.18, 3.08), (2.24, 2.70), (2.38, 2.32), (2.42, 1.86), width=0.6)
    line(c, (2.26, 3.08), (2.36, 2.70), (2.58, 2.34), (2.72, 2.00), width=0.6)
    c.segment((0.78, 3.13), (2.50, 3.13), color="ink", width=2.0)
    for y in (2.86, 2.60):
        line(c, (1.54, y), (1.70, y + 0.05), (1.86, y - 0.02), (2.02, y + 0.03), width=0.8, color="muted")


def opener(c):
    """Somebody stands at the window, looks to the right and pushes the wing."""
    y0 = 0.32
    limb(c, [(0.50, 1.16), (0.44, 0.74), (0.38, y0 + 0.08)], 0.20, fill=GREY)
    c.polygon(closed((0.28, y0), (0.28, y0 + 0.11), (0.42, y0 + 0.11), (0.56, y0 + 0.05), (0.56, y0)), fill=DARK, color="ink", width=0.8)
    limb(c, [(0.58, 1.16), (0.66, 0.74), (0.64, y0 + 0.04)], 0.20, fill=GREY)
    c.polygon(closed((0.54, y0 - 0.04), (0.54, y0 + 0.07), (0.68, y0 + 0.07), (0.84, y0 + 0.01), (0.84, y0 - 0.04)), fill=DARK, color="ink", width=0.8)
    # the far arm
    limb(c, [(0.66, 1.72), (0.90, 1.74), (1.10, 1.92)], 0.12, fill=SOFT)
    q = put(0.66, 2.10, 0.56, 6, True)
    face(c, q)
    hair(c, q, DARK, long=True)
    c.polygon(closed((0.38, 1.12), (0.36, 1.44), (0.42, 1.74), (0.56, 1.85), (0.70, 1.82), (0.77, 1.70), (0.75, 1.42), (0.74, 1.10)), fill=RED, color="ink", width=1.0)
    limb(c, [(0.58, 1.72), (0.84, 1.62), (1.08, 1.84), (1.32, 2.06)], 0.13, fill=RED)
    c.polygon(oval(1.37, 2.10, 0.065, 0.055), fill="white", color="ink", width=0.9)


def bed(c):
    y0 = 0.34
    # head and foot of the bed
    c.polygon([(4.28, y0), (4.38, y0), (4.38, 1.66), (4.28, 1.66)], fill=SOFT, color="ink", width=1.0)
    c.polygon([(2.14, y0), (2.24, y0), (2.24, 1.02), (2.14, 1.02)], fill=SOFT, color="ink", width=1.0)
    c.polygon([(2.24, y0 + 0.14), (4.28, y0 + 0.14), (4.28, y0 + 0.30), (2.24, y0 + 0.30)], fill=SOFT, color="ink", width=0.9)
    c.polygon([(2.24, y0 + 0.30), (4.28, y0 + 0.30), (4.28, y0 + 0.52), (2.24, y0 + 0.52)], fill="white", color="ink", width=0.9)
    # two pillows
    c.polygon(closed((4.02, 0.86), (3.90, 1.02), (3.98, 1.30), (4.12, 1.52), (4.24, 1.50), (4.28, 1.20), (4.27, 0.88)), fill="white", color="ink", width=0.9)
    c.polygon(closed((3.92, 0.86), (3.80, 1.00), (3.86, 1.22), (4.00, 1.42), (4.13, 1.38), (4.18, 1.10), (4.16, 0.87)), fill="white", color="ink", width=0.9)


def ill(c):
    """Somebody sits up in bed, looks to the left and holds a tissue to the nose."""
    q = put(3.72, 1.83, 0.60, -12)
    face(c, q, "shut")
    hair(c, q, SOFT)
    ear(c, q)
    line(c, *q([(-0.36, 0.13), (-0.31, 0.155), (-0.25, 0.13)]), width=1.0)
    c.polygon(closed((3.44, 0.88), (3.44, 1.12), (3.50, 1.38), (3.62, 1.52), (3.78, 1.53), (3.92, 1.44), (3.98, 1.18), (3.96, 0.86)), fill="white", color="ink", width=1.0)
    for x in (3.52, 3.62, 3.72):
        line(c, (x, 0.98), (x + 0.03, 1.22), (x + 0.08, 1.42), width=0.5, color="muted")
    # the blanket over the legs
    c.polygon(closed((2.22, 0.80), (2.21, 1.00), (2.30, 1.16), (2.46, 1.14), (2.70, 1.16), (2.96, 1.30), (3.16, 1.30), (3.38, 1.14), (3.66, 1.10), (3.74, 0.98), (3.70, 0.74), (3.50, 0.70), (2.90, 0.72),
                     (2.40, 0.68), n=6), fill=RED, color="ink", width=1.0)
    line(c, (2.56, 0.78), (2.80, 1.00), (3.04, 1.16), width=0.6)
    line(c, (3.02, 0.80), (3.20, 0.96), (3.30, 1.08), width=0.6)
    # the arm and the tissue
    limb(c, [(3.78, 1.38), (3.64, 1.10), (3.42, 1.18), (3.38, 1.50), (3.42, 1.66)], 0.13, fill="white")
    x, y = q([(-0.47, -0.17)])[0]
    c.polygon([(x - 0.13, y + 0.06), (x - 0.03, y + 0.09), (x + 0.08, y + 0.07), (x + 0.12, y - 0.04), (x + 0.07, y - 0.17), (x + 0.01, y - 0.12), (x - 0.06, y - 0.19), (x - 0.10, y - 0.06)], fill="white",
              color="ink", width=1.0)
    c.polygon(oval(x + 0.02, y - 0.10, 0.07, 0.06), fill="white", color="ink", width=0.9)


def bedside(c):
    y0, t = 0.34, 1.00
    c.polygon([(4.46, y0 + 0.08), (5.20, y0 + 0.08), (5.20, t), (4.46, t)], fill=SOFT, color="ink", width=1.0)
    c.segment((4.52, y0), (4.52, y0 + 0.08), color="ink", width=2.6)
    c.segment((5.14, y0), (5.14, y0 + 0.08), color="ink", width=2.6)
    c.polygon([(4.52, 0.72), (5.14, 0.72), (5.14, 0.93), (4.52, 0.93)], fill="white", color="ink", width=0.8)
    c.circle((4.83, 0.825), 0.025, fill="ink", color=None)
    c.polygon([(4.42, t), (5.24, t), (5.24, t + 0.06), (4.42, t + 0.06)], fill=SOFT, color="ink", width=1.0)
    tissue_box(c, 4.64, t + 0.06, 1.0)
    cup(c, 5.03, t + 0.06, 1.0, steam=True)
    # the thermometer lies in front of the cup and the box
    q = put(4.86, t + 0.09, 1.0, 8)
    c.polygon(q(closed((-0.16, 0.0), (-0.14, 0.03), (0.12, 0.035), (0.17, 0.0), (0.12, -0.035), (-0.14, -0.03), n=4)), fill="white", color="ink", width=0.9)
    c.path(q([(-0.12, 0.0), (0.02, 0.0)]), color="accent", width=1.8)


def bin_(c):
    x, y = 3.06, 0.12
    crumpled(c, x - 0.07, y + 0.36, 0.9)
    crumpled(c, x + 0.09, y + 0.36, 0.9)
    crumpled(c, x + 0.01, y + 0.42, 0.9)
    c.polygon([(x - 0.20, y + 0.40), (x - 0.15, y), (x + 0.15, y), (x + 0.20, y + 0.40)], fill="white", color="ink", width=1.1)
    for u in np.linspace(-0.12, 0.12, 5):
        c.segment((x + u * 1.2, y + 0.36), (x + u, y + 0.04), color="ink", width=0.5)
    crumpled(c, x + 0.44, y + 0.02, 1.0)


@figure("f12-13-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a bedroom by day. Somebody sits up in bed against two pillows and holds a tissue to the nose. On the small table beside the bed stand a box of tissues, "
            "a cup that steams and a thermometer. A bin with used tissues is on the floor. At the window somebody pushes a wing of the window open, and the curtain blows into the room.")
def plate(c):
    c.view(0, W, 0, H)
    room(c)
    bed(c)
    opener(c)
    ill(c)
    bedside(c)
    bin_(c)
    # a picture on the wall: a boat
    c.polygon([(4.36, 2.36), (5.02, 2.36), (5.02, 2.90), (4.36, 2.90)], fill="white", color="ink", width=1.2)
    c.polygon([(4.52, 2.54), (4.86, 2.54), (4.80, 2.46), (4.58, 2.46)], fill=GREY, color="ink", width=0.8)
    c.polygon([(4.70, 2.56), (4.70, 2.82), (4.86, 2.58)], fill=PALE, color="ink", width=0.8)
    c.polygon([(0.03, 0.03), (W - 0.03, 0.03), (W - 0.03, H - 0.03), (0.03, H - 0.03)], fill=None, color="ink", width=1.2)
