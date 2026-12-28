"""L5, Chapter 1, fig:l5-01-day-strip (03-the-plan-of-a-day.md). The six steps of a day outside, one panel for each step of
mech:l5-01-day-plan."""

import numpy as np

import _l5_01 as d
from _l5_01 import BLUE, BROWN, CODE, GREEN, PAPER, boxed, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.2
PANELS = 6
PW, PH = 1.7, 1.3
NAMES = ["question", "place", "permission", "sky", "a person", "back"]


def question(c, x, y):
    boxed(c, x - 0.62, y - 0.48, x + 0.02, y + 0.42, fill=PAPER)
    c.text((x - 0.3, y + 0.17), "\\textbf{?}", color="accent")
    d.scrawl(c, x - 0.52, x - 0.08, y - 0.06, 4, step=0.1)
    d.dragonfly(c, x + 0.42, y + 0.02, 0.66, 60)


def place(c, x, y):
    boxed(c, x - 0.66, y - 0.5, x + 0.66, y + 0.44, fill=tint(GREEN, 0.85))
    c.polygon([(x - 0.66, y - 0.3), (x - 0.2, y - 0.22), (x - 0.02, y + 0.44), (x + 0.12, y + 0.44), (x - 0.06, y - 0.34), (x - 0.66, y - 0.44)], fill="white", color="ink", width=0.7)
    d.Pen(c, x + 0.36, y - 0.08, 0.5).blob([(-0.42, 0.0), (-0.2, 0.3), (0.2, 0.24), (0.42, 0.0), (0.16, -0.32), (-0.24, -0.26)], fill=tint(BLUE, 0.4), width=0.8)
    for m in (-1, 1):
        c.segment((x + 0.05 - 0.06 * m, y - 0.38), (x + 0.05 + 0.06 * m, y - 0.26), color="accent", width=2.0)
    for a, b in ((-0.45, 0.22), (-0.24, 0.12)):
        d.tree(c, x + a, y + b - 0.16, 0.32)


def permission(c, x, y):
    c.segment((x - 0.76, y - 0.5), (x + 0.76, y - 0.5), color="ink", width=0.9)
    for a in (-0.16, 0.24):
        boxed(c, x + a - 0.03, y - 0.5, x + a + 0.03, y + 0.06, fill=tint(BROWN, 0.3))
    for b in (-0.38, -0.22, -0.06):
        boxed(c, x - 0.13, y + b - 0.025, x + 0.21, y + b + 0.025, fill=tint(BROWN, 0.55), width=0.6)
    for k in range(3):
        boxed(c, x + 0.36 + 0.16 * k, y - 0.5, x + 0.4 + 0.16 * k, y - 0.06, fill=tint(BROWN, 0.55), width=0.5)
    d.person(c, x - 0.45, y - 0.5, 0.86, hat="cap", book=False)
    d.person(c, x + 0.5, y - 0.5, 0.86, hat="wide", top=tint(GREEN, 0.6), legs=tint("ink", 0.6), book=False)


def sky(c, x, y):
    d.sun(c, x - 0.48, y + 0.16, 0.14)
    d.cloud(c, x + 0.3, y + 0.2, 0.68)
    d.bolt(c, x + 0.32, y - 0.06, 0.4)
    t = np.linspace(0, 1, 50)
    for k in range(3):
        c.path(np.stack([x - 0.68 + 1.36 * t, y - 0.33 - 0.09 * k + 0.03 * np.sin(8 * np.pi * t + k)], axis=1), color=tint(BLUE, 0.1), width=1.4)


def someone(c, x, y):
    p = d.Pen(c, x - 0.48, y - 0.52, 0.9)
    p.blob([(-0.28, 0.0), (-0.24, 0.24), (-0.08, 0.32), (0.08, 0.32), (0.24, 0.24), (0.28, 0.0)], fill=tint(GREEN, 0.55), width=0.8)
    p.poly([(-0.05, 0.28), (0.05, 0.28), (0.05, 0.4), (-0.05, 0.4)], fill=d.SKIN, width=0.6)
    p.blob([(-0.17, 0.56), (-0.12, 0.42), (0.0, 0.36), (0.12, 0.42), (0.17, 0.56), (0.1, 0.72), (-0.1, 0.72)], fill=d.SKIN, width=0.8)
    p.blob([(-0.19, 0.52), (-0.19, 0.7), (0.0, 0.82), (0.19, 0.7), (0.19, 0.52), (0.12, 0.66), (-0.06, 0.68)], fill="ink", width=0.5)
    for m in (-1, 1):
        p.disc(0.06 * m, 0.55, 0.02)
    p.line([(-0.05, 0.45), (0.0, 0.43), (0.05, 0.45)], width=0.8)
    c.rounded_rect(x - 0.18, y - 0.08, x + 0.78, y + 0.42, 0.08, color="ink", width=0.8, fill="white")
    c.polygon([(x - 0.16, y + 0.16), (x - 0.29, y + 0.02), (x - 0.16, y + 0.05)], fill="white", color=None)
    c.path([(x - 0.18, y + 0.16), (x - 0.29, y + 0.02), (x - 0.18, y + 0.05)], color="ink", width=0.8)
    d.lines(c, x + 0.3, y + 0.25, ["home", "at 11"], color="ink")


def back(c, x, y):
    boxed(c, x - 0.74, y - 0.52, x + 0.18, y + 0.44, fill=tint("ink", 0.2))
    boxed(c, x - 0.69, y - 0.4, x + 0.13, y + 0.38, fill=tint(BLUE, 0.85), width=0.4)
    c.circle((x - 0.28, y - 0.46), 0.03, color=None, fill="white", n=14)
    c.rounded_rect(x - 0.65, y - 0.1, x + 0.09, y + 0.3, 0.06, color="ink", width=0.6, fill="white")
    d.lines(c, x - 0.28, y + 0.19, ["I am", "back"], color="ink")
    d.clock(c, x + 0.5, y - 0.02, 0.25)


DRAW = [question, place, permission, sky, someone, back]
assert len(DRAW) == len(NAMES) == PANELS


@figure("l5-01-day-strip", size=(W, H), aspect="equal",
        alt="Six panels in two rows. Panel 1, question: a sheet with a question mark and a dragonfly. Panel 2, place: a sketch map with"
            " a road, a pond and a cross. Panel 3, permission: two people talk at a gate. Panel 4, sky: a sun, a cloud with a lightning"
            " bolt, and a wave. Panel 5, a person: a head with a speech bubble that says home at 11. Panel 6, back: a phone with the"
            " message I am back, and a clock at 11.")
def strip(c):
    c.view(0, W, 0, H)
    for k, (draw, name) in enumerate(zip(DRAW, NAMES)):
        x = 0.87 + 1.775 * (k % 3)
        y = 2.51 - 1.62 * (k // 3)
        c.rounded_rect(x - PW / 2, y - PH / 2 - 0.02, x + PW / 2, y + PH / 2 - 0.02, 0.05, color="muted", width=0.8, fill="white")
        draw(c, x, y)
        c.text((x, y - PH / 2 - 0.13), f"\\strut {k + 1}~~{name}", color="accent")
