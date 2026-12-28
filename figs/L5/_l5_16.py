"""Helpers shared by the figures of L5, Chapter 16, "Care".

Canvases are drawn in inches unless a program says otherwise. A person is drawn from the side, facing right, in units of the
own height, and the birds come from the helpers of Chapter 7 with three more postures of a pigeon. No photograph was
traced."""

import numpy as np

import _l5_07 as birds
from _l5_07 import DARK, FAINT, GREEN, GREY, PALE, RED, SKY, SOFT, WOOD, Bird, lines, oval, put, w  # noqa: F401
from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"
SKIN = tint("membrane", 0.62)
SOIL = tint("membrane", 0.62)
SHIRT = tint("water", 0.55)
TROUSERS = tint("membrane", 0.4)
PAPER = tint("membrane", 0.93)

# a pigeon that pecks, one that stands tall and looks
birds.BIRDS["pigeon-peck"] = Bird(
    [(-0.21, 0.09, .11), (-0.08, 0.10, .22), (0.07, 0.08, .28), (0.18, 0.01, .21), (0.235, -0.07, .125), (0.25, -0.11, .10)],
    (0.255, -0.125, .066), (.068, .024, -62, .2), (.34, .085, .12, 170), (0.03, .11, 0.03), foot=0.055)
birds.BIRDS["pigeon-alert"] = Bird(
    [(-0.19, -0.02, .11), (-0.08, 0.02, .22), (0.05, 0.09, .27), (0.14, 0.19, .20), (0.17, 0.30, .105), (0.175, 0.39, .085)],
    (0.19, 0.42, .064), (.068, .024, 0, .3), (.34, .085, .12, 200), (0.02, .10, 0.02), foot=0.055)


def flying(c, x, y, s, fill=DARK):
    """A pigeon on the wing, seen from the side, s from the bill to the tail."""
    def q(pts):
        return sh.place(np.asarray(pts, float), (x, y), 18, s)
    c.polygon(q(sh.spline([(0.16, 0.05), (0.34, 0.26), (0.36, 0.50), (0.30, 0.68), (0.16, 0.46), (-0.02, 0.05)], 8, closed=True)), fill=GREY, color=None)
    body = sh.union([sh.tube(sh.spline([(-0.25, 0.0), (-0.1, 0.0), (0.1, 0.02), (0.25, 0.05), (0.36, 0.07)], 10),
                             np.interp(np.linspace(0, 4, 41), np.arange(5), [.09, .19, .22, .15, .10])),
                     oval(*(0.38, 0.08), 0.058), np.array([(-0.2, 0.05), (-0.52, 0.09), (-0.54, -0.07), (-0.2, -0.05)])], 0.005, 2.0, step=0.012)
    c.polygon(q(body), fill=fill, color=None)
    c.polygon(q([(0.425, 0.10), (0.50, 0.075), (0.425, 0.06)]), fill=fill, color=None)
    c.polygon(q(sh.spline([(0.16, 0.04), (0.16, 0.30), (0.02, 0.58), (-0.22, 0.76), (-0.20, 0.44), (-0.12, 0.02)], 8, closed=True)), fill=fill, color="white", width=0.5)


POSES = {
    # hip, far leg, near leg, top of the back, near arm, head
    "walk": dict(hip=(0, .49), far=[(0, .49), (-.03, .27), (-.14, .05)], near=[(0, .49), (.075, .28), (.10, .03)],
                 neck=(.02, .81), arm=[(.01, .77), (.05, .62), (.13, .53)], back=[(.01, .77), (-.05, .62), (-.05, .50)], head=(.045, .915)),
    "stand": dict(hip=(0, .49), far=[(0, .49), (-.005, .27), (-.02, .03)], near=[(0, .49), (.02, .27), (.015, .03)],
                  neck=(.01, .81), arm=[(.0, .77), (-.015, .62), (.02, .48)], back=[(.0, .77), (-.02, .62), (.0, .5)], head=(.03, .915)),
    "look": dict(hip=(0, .49), far=[(0, .49), (-.005, .27), (-.02, .03)], near=[(0, .49), (.02, .27), (.015, .03)],
                 neck=(.01, .81), arm=[(.0, .76), (.035, .70), (.075, .70), (.105, .78), (.118, .875)], back=[(.0, .77), (.05, .69), (.12, .87)], head=(.03, .915)),
    "crouch": dict(hip=(-.06, .20), far=[(-.06, .20), (.13, .27), (.09, .03)], near=[(-.06, .20), (.16, .24), (.12, .03)],
                   neck=(.06, .50), arm=[(.04, .46), (.13, .34), (.20, .28)], back=[(.04, .46), (.11, .36), (.18, .30)], head=(.09, .605)),
}


def person(c, x, y, h, pose="walk", flip=False, shirt=SHIRT, trousers=TROUSERS, plain=None):
    """A person h high from the side with the feet at y. `plain` draws one flat colour in place of clothes."""
    p = POSES[pose]
    n = 8

    def q(pts):
        return sh.place(np.asarray(pts, float), (x, y), 0, h, flip)

    def limb(pts, wide, fill):
        line = sh.spline(pts, n)
        t = sh.tube(line, np.interp(np.linspace(0, 1, len(line)), np.linspace(0, 1, len(wide)), wide))
        c.polygon(q(t), fill=plain or fill, color=plain or "ink", width=0.6)

    def foot(end):
        a, b = end
        c.polygon(q([(a - .035, b + .025), (a + .03, b + .03), (a + .085, b - .012), (a + .08, b - .03), (a - .038, b - .03)]),
                  fill=plain or tint("ink", 0.25), color=plain or "ink", width=0.5)

    limb(p["back"], [.05, .045, .035], shirt)
    foot(p["far"][-1]); limb(p["far"], [.105, .075, .05], trousers)
    foot(p["near"][-1]); limb(p["near"], [.11, .08, .052], trousers)
    hx, hy = p["head"]
    c.polygon(q(sh.tube([(p["neck"][0], p["neck"][1] - .03), (hx - .005, hy - .03)], [.055, .05])), fill=plain or SKIN, color=plain or "ink", width=0.5)
    limb([p["hip"], tuple((np.array(p["hip"]) + p["neck"]) / 2 + (-.012, 0)), p["neck"]], [.135, .15, .125], shirt)
    c.polygon(q(oval(hx, hy, .052, .066)), fill=plain or SKIN, color=plain or "ink", width=0.6)
    c.polygon(q([(hx + .048, hy + .012), (hx + .068, hy - .012), (hx + .046, hy - .02)]), fill=plain or SKIN, color=None)
    hair = sh.spline([(hx + .03, hy + .06), (hx - .02, hy + .078), (hx - .06, hy + .04), (hx - .062, hy - .02), (hx - .035, hy - .03), (hx - .02, hy + .015), (hx + .015, hy + .035)], 6, closed=True)
    c.polygon(q(hair), fill=plain or tint("ink", 0.1), color=None)
    limb(p["arm"], [.055, .048, .036], shirt)
    ax, ay = p["arm"][-1]
    if pose == "look":
        c.polygon(q([(ax - .035, ay + .035), (ax + .045, ay + .04), (ax + .045, ay - .005), (ax - .035, ay)]), fill="ink", color=None)
    c.polygon(q(oval(ax, ay, .022)), fill=plain or SKIN, color=plain or "ink", width=0.5)


def penguin(c, x, y, m):
    """A yellow-eyed penguin that lies on its nest and looks to the left, m inches of paper for one metre."""
    def q(pts):
        return sh.place(np.asarray(pts, float), (x, y), 0, m, True)
    body = sh.union([sh.tube(sh.spline([(-0.33, 0.06), (-0.2, 0.12), (0.0, 0.17), (0.15, 0.22), (0.21, 0.33), (0.22, 0.41)], 12),
                             np.interp(np.linspace(0, 5, 61), np.arange(6), [.05, .18, .27, .25, .15, .12])), oval(0.235, 0.44, 0.075, 0.066)], 0.004, 2.4, step=0.01)
    c.polygon(q(body), fill=DARK, color="ink", width=0.8)
    breast = sh.spline([(0.265, 0.36), (0.285, 0.25), (0.26, 0.13), (0.16, 0.055), (0.0, 0.045), (0.09, 0.12), (0.18, 0.21), (0.215, 0.34)], 8, closed=True)
    c.polygon(birds.clip(q(breast), q(body)), fill="white", color=None)
    c.polygon(q(body), fill=None, color="ink", width=0.8)
    c.polygon(q(sh.spline([(0.10, 0.27), (0.12, 0.19), (0.02, 0.09), (-0.14, 0.055), (-0.06, 0.14), (0.02, 0.24)], 8, closed=True)), fill=tint("ink", 0.35), color="ink", width=0.6)
    c.polygon(q([(0.295, 0.465), (0.36, 0.452), (0.395, 0.428), (0.35, 0.425), (0.30, 0.418)]), fill=RED, color="ink", width=0.6)
    c.path(q(sh.spline([(0.295, 0.478), (0.25, 0.474), (0.20, 0.466), (0.165, 0.45)], 6)), color=tint("membrane", 0.45), width=1.8)
    c.polygon(q(oval(0.262, 0.455, 0.013)), fill="white", color="ink", width=0.5)


def woodlouse(c, x, y, s, angle=0.0, fill=GREY):
    def q(pts):
        return sh.place(np.asarray(pts, float), (x, y), angle, s)
    for k in range(7):
        t = -0.28 + 0.095 * k
        c.path(q([(t, 0.05), (t + 0.02 * (k - 3), -0.13)]), color="ink", width=0.5)
    c.path(q([(0.45, 0.06), (0.56, 0.13), (0.66, 0.06)]), color="ink", width=0.5)
    c.polygon(q([(-0.5, -0.06)] + [(0.5 * np.cos(a), -0.06 + 0.30 * np.sin(a)) for a in np.radians(np.linspace(180, 0, 20))]), fill=fill, color="ink", width=0.5)
    for k in range(5):
        t = -0.28 + 0.14 * k
        c.path(q([(t, -0.06), (t + 0.02, -0.06 + 0.29 * np.sqrt(1 - (t / 0.5) ** 2))]), color="ink", width=0.35)


BOOT = [(0.0, 0.10), (0.0, 0.42), (0.06, 0.62), (0.05, 1.0), (0.42, 1.02), (0.44, 0.72), (0.56, 0.52), (0.82, 0.42), (0.98, 0.30), (1.0, 0.10)]


def boot(c, x, y, s, mud=0.0, seeds=False, fill=WOOD, key="mud"):
    """A walking boot from the side, s long, the sole at y. `mud` from 0 to 1 is the share of earth on it."""
    def q(pts):
        return sh.place(np.asarray(pts, float), (x, y), 0, s)
    up = np.vstack([[BOOT[0]], sh.spline(BOOT[1:-1], 6), [BOOT[-1]]])
    c.polygon(q(up), fill=tint(fill, 0.3), color="ink", width=0.9)
    c.path(q([(0.02, 0.42), (0.2, 0.38), (0.32, 0.12)]), color="ink", width=0.5)
    for k in range(4):
        a = np.array([0.43 + 0.012 * k ** 2 + 0.03 * k, 0.86 - 0.115 * k])
        c.path(q([a, a + (-0.13, -0.03)]), color="ink", width=1.0)
    c.polygon(q([(-0.02, 0.10), (1.02, 0.10), (1.02, 0.03), (-0.02, 0.03)]), fill=tint("ink", 0.3), color="ink", width=0.7)
    for k in range(8):
        a = 0.0 + 0.13 * k
        c.polygon(q([(a, 0.03), (a + 0.075, 0.03), (a + 0.065, -0.05), (a + 0.01, -0.05)]), fill=tint("ink", 0.3), color="ink", width=0.5)
    rs = sh.rng("l5-16", key)
    if mud:
        for k in range(int(7 * mud)):
            a = 0.075 + 0.13 * k
            c.polygon(q(sh.blob(0.045, 0.045, rough=0.15, rs=rs, n=14) + (a + 0.025, 0.0)), fill=tint(WOOD, 0.05), color=None)
        for _ in range(int(16 * mud)):
            a, b = rs.uniform(0.02, 0.97), rs.uniform(0.12, 0.30)
            c.polygon(q(sh.blob(0.035, 0.022, rough=0.2, rs=rs, n=12) + (a, b)), fill=tint(WOOD, 0.05), color=None)
    if seeds:
        for a in (0.10, 0.49, 0.88):
            c.polygon(q(oval(a, -0.01, 0.034, 0.02, angle=30)), fill="accent", color=None)


def cross(c, x, y, r, width=1.8):
    c.segment((x - r, y - r), (x + r, y + r), color="accent", width=width)
    c.segment((x - r, y + r), (x + r, y - r), color="accent", width=width)


def tuft(c, x, y, h, n=7, key="t", color=GREEN, spread=0.35):
    """A tuft of narrow leaves."""
    rs = sh.rng("l5-16", key, round(x, 3))
    for k in range(n):
        lean = spread * (2 * k / max(n - 1, 1) - 1) + rs.uniform(-0.05, 0.05)
        t = h * rs.uniform(0.75, 1.05)
        c.path(sh.spline([(x + 0.02 * lean, y), (x + 0.4 * lean * t, y + 0.6 * t), (x + lean * t, y + t * (1 - 0.35 * abs(lean)))], 6), color=color, width=0.9)
