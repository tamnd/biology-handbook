"""P1, Chapter 15, fig:p1-15-opening-plate (index.md). A breakfast table by a window, holding only plants: rice, bread,
maize, potatoes and a sweet potato, and bananas, with a cotton shirt over a chair and a jute sack on the floor."""

import numpy as np

from _p1_15 import w, GREEN, GREY, STRAW, FLESH, WALL
from bhb.figlib import tint
from bhb.figlib import figure

W, H = w(1), 3.40
FLOOR = 0.56
TOP = 1.78                       # the table top

ALT = ("A breakfast table by a window: a bowl of cooked rice with two chopsticks, a loaf with two cut slices, a maize "
       "cob, a basket of two potatoes and a sweet potato, and a bunch of bananas. A short-sleeved cotton shirt hangs "
       "over a wooden chair at the left, a jute sack on the floor at the right.")

WOOD = tint("wall", 0.4)


def oval(c, x, y, a, b, **kw):
    t = np.linspace(0, 2 * np.pi, 48)
    c.polygon(np.column_stack([x + a * np.cos(t), y + b * np.sin(t)]), **kw)


def window(c):
    c.polygon([(1.35, 1.98), (3.75, 1.98), (3.75, 3.18), (1.35, 3.18)],
              fill=tint("water", 0.7), color="ink", width=1.1)
    c.segment((2.55, 1.98), (2.55, 3.18), color="ink", width=0.9)
    c.segment((1.35, 2.58), (3.75, 2.58), color="ink", width=0.9)


def table(c):
    c.polygon([(0.80, TOP), (4.80, TOP), (4.80, TOP - 0.14), (0.80, TOP - 0.14)],
              fill=WOOD, color="ink", width=1.0)
    for lx in (1.05, 4.55):
        c.polygon([(lx, TOP - 0.14), (lx + 0.12, TOP - 0.14), (lx + 0.12, FLOOR), (lx, FLOOR)],
                  fill=WOOD, color="ink", width=1.0)


def bananas(c, x):
    # a hand of bananas lying on the table, each finger a crescent curving from a crown
    crown = (x - 0.30, TOP + 0.24)
    for k in range(4):
        dy = 0.045 * k
        p0 = (crown[0] + 0.03, crown[1] - 0.02 + dy)
        tip = (x + 0.33 - 0.03 * k, TOP + 0.06 + dy)
        belly = ((p0[0] + tip[0]) / 2, TOP - 0.07 + dy)      # outer edge, lower
        inner = ((p0[0] + tip[0]) / 2 + 0.03, TOP + 0.02 + dy)  # inner edge, higher
        c.spline([p0, belly, tip, inner], color="ink", width=0.8, fill=STRAW, closed=True)
        c.circle(tip, 0.016, fill=tint("wall", 0.2), color=None)
    # the green crown where the fingers join
    c.circle(crown, 0.035, fill=GREEN, color="ink", width=0.5)
    c.spline([(crown[0] - 0.07, crown[1] + 0.10), crown], color=GREEN, width=2.4, cap="round")


def bowl(c, x):
    c.spline([(x - 0.30, TOP + 0.30), (x - 0.27, TOP + 0.08), (x, TOP + 0.01),
              (x + 0.27, TOP + 0.08), (x + 0.30, TOP + 0.30)], color="ink", width=1.2, fill=FLESH)
    # a mound of rice
    oval(c, x, TOP + 0.30, 0.27, 0.08, fill=tint("wall", 0.75), color="ink", width=0.8)
    for cx in (x - 0.12, x, x + 0.12):
        c.circle((cx, TOP + 0.32), 0.03, fill="white", color=GREY, width=0.4)
    # two chopsticks
    for dx in (0.10, 0.16):
        c.segment((x + dx, TOP + 0.31), (x + dx + 0.14, TOP + 0.68), color=tint("wall", 0.25), width=1.6)


def loaf(c, x):
    c.spline([(x - 0.34, TOP), (x - 0.30, TOP + 0.20), (x, TOP + 0.28),
              (x + 0.30, TOP + 0.20), (x + 0.34, TOP)], color="ink", width=1.1, fill=STRAW)
    c.segment((x - 0.34, TOP), (x + 0.34, TOP), color="ink", width=1.0)
    # two cut slices leaning at the right, each with a rounded crust top
    for k in (0, 1):
        bx = x + 0.38 + k * 0.13
        c.polygon([(bx, TOP), (bx + 0.11, TOP), (bx + 0.13, TOP + 0.16), (bx + 0.09, TOP + 0.23),
                   (bx + 0.02, TOP + 0.23), (bx - 0.02, TOP + 0.16)],
                  fill=tint("wall", 0.78), color="ink", width=0.8)
        c.spline([(bx - 0.02, TOP + 0.16), (bx + 0.02, TOP + 0.23), (bx + 0.09, TOP + 0.23),
                  (bx + 0.13, TOP + 0.16)], color=tint("wall", 0.35), width=1.3)


def cob(c, x):
    # a maize cob lying on the table
    cy = TOP + 0.15
    oval(c, x, cy, 0.30, 0.13, fill=tint("wall", 0.6), color="ink", width=1.0)
    for i in range(5):
        yy = cy - 0.08 + i * 0.04
        c.segment((x - 0.24, yy), (x + 0.22, yy), color=tint("wall", 0.3), width=0.4)
    for j in np.linspace(-0.22, 0.22, 7):
        hh = 0.11 * np.sqrt(max(0.0, 1.0 - (j / 0.30) ** 2))
        c.segment((x + j, cy - hh), (x + j, cy + hh), color=tint("wall", 0.3), width=0.4)
    # a short green husk leaf folded back at the left end
    c.spline([(x - 0.28, cy + 0.04), (x - 0.34, cy + 0.12), (x - 0.30, cy + 0.16)],
             color=GREEN, width=1.2, cap="round")


def basket(c, x):
    # two potatoes and one sweet potato first, so the rim overlaps their base
    c.circle((x - 0.13, TOP + 0.30), 0.10, fill=tint("wall", 0.6), color="ink", width=0.8)
    c.circle((x + 0.08, TOP + 0.28), 0.095, fill=tint("wall", 0.6), color="ink", width=0.8)
    oval(c, x + 0.23, TOP + 0.34, 0.17, 0.07, fill=FLESH, color="ink", width=0.8)
    c.polygon([(x - 0.30, TOP + 0.26), (x + 0.30, TOP + 0.26), (x + 0.24, TOP + 0.0), (x - 0.24, TOP + 0.0)],
              fill=tint("wall", 0.45), color="ink", width=1.0)
    for u in np.linspace(-0.26, 0.26, 7):
        c.segment((x + u, TOP + 0.26), (x + u * 0.82, TOP + 0.0), color=tint("wall", 0.2), width=0.4)


def chair_shirt(c):
    # the chair back at the left
    for lx in (0.28, 0.62):
        c.segment((lx, FLOOR), (lx, 2.32), color="ink", width=2.0)
    c.segment((0.28, 2.30), (0.62, 2.30), color="ink", width=2.0)
    c.segment((0.28, 2.10), (0.62, 2.10), color="ink", width=1.4)
    # a seat and two front legs, so the chair reads as a chair
    c.polygon([(0.22, 1.46), (0.80, 1.46), (0.74, 1.56), (0.28, 1.56)],
              fill=tint("wall", 0.45), color="ink", width=1.1)
    for lx in (0.34, 0.72):
        c.segment((lx, FLOOR), (lx, 1.50), color="ink", width=1.8)
    # a short-sleeved shirt draped over it, with a sleeve out at each shoulder
    sx = 0.45
    c.polygon([(sx - 0.24, 2.22), (sx - 0.10, 2.30), (sx + 0.10, 2.30), (sx + 0.24, 2.22),
               (sx + 0.34, 2.12), (sx + 0.30, 1.96), (sx + 0.18, 2.00), (sx + 0.15, 1.55),
               (sx - 0.15, 1.55), (sx - 0.18, 2.00), (sx - 0.30, 1.96), (sx - 0.34, 2.12)],
              fill=tint("muted", 0.78), color="ink", width=0.9)
    c.spline([(sx - 0.07, 2.28), (sx, 2.20), (sx + 0.07, 2.28)], color="ink", width=0.6)


def sack(c, x):
    c.spline([(x - 0.26, FLOOR), (x - 0.30, 1.00), (x - 0.22, 1.24), (x - 0.08, 1.30),
              (x + 0.08, 1.30), (x + 0.22, 1.24), (x + 0.30, 1.00), (x + 0.26, FLOOR)],
             color="ink", width=1.1, fill=tint("wall", 0.5), closed=True)
    # a tied neck
    c.spline([(x - 0.08, 1.30), (x - 0.04, 1.44), (x - 0.10, 1.52)], color="ink", width=1.0, cap="round")
    c.spline([(x + 0.08, 1.30), (x + 0.04, 1.44), (x + 0.10, 1.52)], color="ink", width=1.0, cap="round")
    for yy in np.linspace(0.95, 1.20, 4):
        c.segment((x - 0.24, yy), (x + 0.24, yy), color=tint("wall", 0.25), width=0.35)


@figure("p1-15-opening-plate", size=(W, H), aspect="equal", alt=ALT)
def opening_plate(c):
    c.view(0, W, 0, H)
    c.segment((0.0, FLOOR), (W, FLOOR), color=GREY, width=0.8)
    window(c)
    chair_shirt(c)
    table(c)
    bananas(c, 1.15)
    bowl(c, 1.92)
    loaf(c, 2.60)
    cob(c, 3.55)
    basket(c, 4.35)
    sack(c, 4.98)
